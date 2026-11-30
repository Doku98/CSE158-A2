"""Reuse the audited baselines and evaluate candidate-level adaptive hybrids.

Baseline definitions remain in models.ipynb. This adapter checks that notebook's
hash and loads named definitions; it does not run its expensive tuning cells.
"""
from pathlib import Path
from types import FunctionType
import ast
import contextlib
import hashlib
import importlib.metadata
import io
import json
import platform
import resource
import time

import numpy as np
import pandas as pd
from scipy import sparse
from scipy.stats import rankdata

SEED = 158
METRICS = ['AUC', 'HR@10', 'NDCG@10', 'MRR']
HIST_BANDS = ['1', '2-4', '5-19', '20+']
SOURCE_SHA256 = '88ec86ae6dddbfe0fb9b9ee530aef3894ecc1379ab550a7cdacf9234da965796'
BASE_COMMIT = '512a2b94c09bd2023dc9dc3e32c3ac01603cfff0'
DATA_FILES = {
    'RAW_recipes.csv': (294520189, '6a8136d1da9e03396a9f52d72200b3fddb8fe103f11e1496effca30ac4e0539f'),
    'RAW_interactions.csv': (349436524, '4e278d2f687b1020f5694e51003a7d6174344b51aebbdf4530de88b5c6a78ee4'),
}
CANDIDATE_HASHES = {
    'validation': '63d35f1d6ef227a79e0330cba74d96e06838f4c82591751ac216a6f14c487750',
    'development': '8513b7c5f7e754a0269d5c76af22a8efd985bd4206480a2d28259a285781c8f2',
}
BASE_PARAMETERS = {'factors': 64, 'reg': 0.001, 'epochs': 20, 'seed': SEED,
                   'tau_days': 730, 'content_history_cap': 50}


def file_hash(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def array_hash(values):
    return hashlib.sha256(np.ascontiguousarray(values).tobytes()).hexdigest()


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, allow_nan=False).encode()).hexdigest()


def package_versions():
    return {'Python': platform.python_version(), **{
        name: importlib.metadata.version(name) for name in
        ['numpy', 'pandas', 'scipy', 'scikit-learn', 'matplotlib', 'ipython', 'jinja2']}}


def peak_memory_gib():
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value / 2**30 if platform.system() == 'Darwin' else value / 2**20


def load_definitions(notebook_path):
    """Load only audited definitions; this function reads no data or saved outputs."""
    path = Path(notebook_path)
    if file_hash(path) != SOURCE_SHA256:
        raise ValueError('models.ipynb differs from the audited source; review before reuse.')
    notebook = json.loads(path.read_text())
    ns = {'np': np, 'pd': pd, 'sparse': sparse, 'rankdata': rankdata,
          'SEED': SEED, 'N_NEG': 100, 'MAX_POS': 5, 'HIST_BANDS': HIST_BANDS,
          'METRICS': METRICS, '__name__': 'recipe_baselines'}
    # Stable cell IDs document exactly which teammate implementations are reused.
    wanted = {
        '637f94f5': {'sample_negatives', 'build_eval_set'},
        'cd346cce': {'evaluate', 'bootstrap_mean_ci', 'paired_difference'},
        '54d9d3f7': {'fit_popularity'},
        '5f6434fd': {'BPRModel'},
        '47645b2a': {'content_scores'},
        'c445213c': {'rank_scale', 'combine_hybrid'},
    }
    cells = {cell['id']: cell for cell in notebook['cells']}
    for cell_id, names in wanted.items():
        tree = ast.parse(''.join(cells[cell_id]['source']))
        nodes = [node for node in tree.body
                 if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in names]
        if {node.name for node in nodes} != names:
            raise ValueError(f'Missing baseline definitions in cell {cell_id}.')
        exec(compile(ast.Module(body=nodes, type_ignores=[]), f'models.ipynb:{cell_id}', 'exec'), ns)
    return ns, cells


class BaselineContext:
    """Original preprocessing, candidates, and selected baseline fits, with checked caches."""
    def __init__(self, notebook_path, data_dir, cache_dir):
        begin = time.perf_counter()
        self.data_dir, self.cache_dir = Path(data_dir), Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        for name, (size, digest) in DATA_FILES.items():
            path = self.data_dir / name
            if not path.exists() or path.stat().st_size != size:
                raise ValueError(f'{path} is missing or not the actual CSV. Retrieve Git LFS data or set RECIPE_DATA_DIR.')
            if file_hash(path) != digest:
                raise ValueError(f'Dataset checksum mismatch: {name}')
        self.ns, self.cells = load_definitions(notebook_path)
        self.ns.update(DATA=self.data_dir, display=lambda *args, **kwargs: None)
        # The original cell creates pre-2010 history, 2010 labels, pre-2011
        # history, and 2011 labels. No 2012 model evaluation is constructed.
        with contextlib.redirect_stdout(io.StringIO()):
            exec(''.join(self.cells['0b40106f']['source']), self.ns)
        self.timing = [{'stage': 'verify data and original preprocessing',
                        'seconds': time.perf_counter() - begin, 'cache_hit': False}]
        self.eval_sets = {}
        self._content_ready = False

    def period(self, split):
        if split == 'validation':
            return self.ns['train'], self.ns['val'], pd.Timestamp('2010-01-01'), SEED
        if split == 'development':
            return self.ns['train_val'], self.ns['test'], pd.Timestamp('2011-01-01'), SEED + 1
        raise ValueError('Only validation (2010) and development (2011) are allowed in Phase 2.')

    def eval_set(self, split):
        if split in self.eval_sets:
            return self.eval_sets[split]
        begin = time.perf_counter()
        history, period, cutoff, seed = self.period(split)
        ev = self.ns['build_eval_set'](history, period, seed)
        pairs, candidates = ev['pairs'], ev['candidates']
        assert array_hash(candidates) == CANDIDATE_HASHES[split]
        assert candidates.shape == (len(pairs), 101)
        assert (np.diff(np.sort(candidates, axis=1), axis=1) > 0).all()
        assert (candidates[:, 0] == pairs.item.to_numpy()).all()
        assert (self.ns['submitted_days'][candidates] <= pairs.date.to_numpy()[:, None]).all()
        assert history.date.lt(cutoff).all() and pairs.date.ge(cutoff).all()
        assert pairs.merge(history[['user_id', 'item']], on=['user_id', 'item']).empty
        assert pairs.groupby('user_id').size().le(5).all()
        seen = pd.concat([history, period]).groupby('user_id').item.agg(set).to_dict()
        for user, rows in pairs.groupby('user_id').indices.items():
            assert not set(candidates[rows, 1:].ravel()) & seen[user]
        counts = np.bincount(history.item.to_numpy(), minlength=self.ns['n_recipes'])
        assert np.array_equal(pairs.warm, counts[candidates[:, 0]] > 0)
        ev['counts'] = counts[candidates]
        self.eval_sets[split] = ev
        self.timing.append({'stage': f'{split} candidates and temporal checks',
                            'seconds': time.perf_counter() - begin, 'cache_hit': False})
        return ev

    def _prepare_content(self):
        if not self._content_ready:
            begin = time.perf_counter()
            # Reuse the original feature construction verbatim, including its
            # phrase normalization and ingredient/tag namespaces.
            exec(''.join(self.cells['c070988d']['source']), self.ns)
            self._content_ready = True
            for key in ['raw_recipes', 'raw_reviews', 'content_metadata']:
                self.ns.pop(key, None)
            self.timing.append({'stage': 'original content dictionaries',
                                'seconds': time.perf_counter() - begin, 'cache_hit': False})

    def scores(self, split, frozen=None):
        if split == 'development':
            verify_freeze(frozen)
        begin = time.perf_counter()
        history, _, cutoff, _ = self.period(split)
        ev = self.eval_set(split)
        manifest = {
            'format': 1, 'source_sha256': SOURCE_SHA256,
            'data_sha256': {name: value[1] for name, value in DATA_FILES.items()},
            'cutoff': str(cutoff.date()), 'split': split,
            'candidate_sha256': array_hash(ev['candidates']),
            'history_sha256': array_hash(history[['user_id', 'item']].to_numpy()),
            'history_date_sha256': array_hash(history.date.to_numpy()),
            'query_sha256': array_hash(ev['pairs'][['user_id', 'item']].to_numpy()),
            'query_date_sha256': array_hash(ev['pairs'].date.to_numpy()),
            'parameters': BASE_PARAMETERS, 'features': ['ingredients', 'tags', 'both'],
            'versions': package_versions(),
        }
        key = canonical_hash(manifest)
        payload, metadata = self.cache_dir / f'{key}.npz', self.cache_dir / f'{key}.json'
        if metadata.exists() and payload.exists():
            saved = json.loads(metadata.read_text())
            if saved['manifest'] != manifest or file_hash(payload) != saved['payload_sha256']:
                raise ValueError('Cache provenance/integrity mismatch; remove the affected cache pair.')
            with np.load(payload, allow_pickle=False) as archive:
                scores = {name: archive[name] for name in archive.files}
            for name, values in scores.items():
                validate_scores(values, ev['candidates'].shape)
                assert array_hash(values) == saved['array_sha256'][name]
            self.timing.append({'stage': f'{split} baseline scores', 'cache_hit': True,
                                'seconds': time.perf_counter() - begin,
                                'original_compute_seconds': saved['compute_seconds'], 'cache_key': key})
            return scores, saved
        scores = {}
        costs = {}
        start = time.perf_counter()
        popularity = self.ns['fit_popularity'](history, cutoff, tau=730)
        scores['popularity'] = popularity[ev['candidates']]
        costs['popularity_fit_and_score'] = time.perf_counter() - start
        start = time.perf_counter()
        model = self.ns['BPRModel'](history, self.ns['n_recipes'], factors=64, reg=0.001, seed=SEED)
        for _ in range(20):
            model.train_epoch()
        costs['bpr_fit'] = time.perf_counter() - start
        start = time.perf_counter()
        scores['bpr'] = model.score(ev['pairs'][['user_id']], ev['candidates'])
        costs['bpr_score'] = time.perf_counter() - start
        assert (scores['bpr'][ev['counts'] == 0] == 0).all()
        del model
        self._prepare_content()
        for feature in ['ingredients', 'tags', 'both']:
            start = time.perf_counter()
            features = self.ns['fit_content_features'](feature, cutoff)
            costs[f'{feature}_fit'] = time.perf_counter() - start
            start = time.perf_counter()
            scores[feature] = self.ns['content_scores'](history, ev, features, history_cap=50)
            costs[f'{feature}_score'] = time.perf_counter() - start
            del features
        for values in scores.values():
            validate_scores(values, ev['candidates'].shape)
        compute_seconds = time.perf_counter() - begin
        np.savez_compressed(payload, **scores)
        saved = {'manifest': manifest, 'payload_sha256': file_hash(payload),
                 'array_sha256': {name: array_hash(values) for name, values in scores.items()},
                 'compute_seconds': compute_seconds, 'component_seconds': costs}
        metadata.write_text(json.dumps(saved, indent=2))
        self.timing.append({'stage': f'{split} baseline scores', 'cache_hit': False,
                            'seconds': time.perf_counter() - begin, 'cache_key': key})
        return scores, saved


def validate_scores(scores, shape=None):
    values = np.asarray(scores, dtype=float)
    if values.ndim != 2 or values.shape[1] < 2:
        raise ValueError('Scores must have at least one positive and one negative candidate.')
    if shape is not None and values.shape != shape:
        raise ValueError('Scores and candidates have different shapes.')
    if not np.isfinite(values).all():
        raise ValueError('Scores contain NaN or infinity.')
    return values


def evaluate_scores(scores, eval_set, original_evaluate, seed=SEED):
    """Use the original tie handling and metrics, with finite/width safeguards.

    A private function-global mapping sets N_NEG from this candidate matrix;
    neither the original function nor its shared globals are modified.
    """
    values = validate_scores(scores, eval_set['candidates'].shape)
    namespace = dict(original_evaluate.__globals__, N_NEG=values.shape[1] - 1)
    evaluator = FunctionType(original_evaluate.__code__, namespace,
                             argdefs=original_evaluate.__defaults__)
    return evaluator(lambda pairs, candidates: values, eval_set, seed=seed)


def scaled_parts(raw, rank_scale):
    return {'popularity': rank_scale(raw['popularity']), 'bpr': rank_scale(raw['bpr']),
            **{feature + '_rank': rank_scale(raw[feature]) for feature in ['ingredients', 'tags', 'both']},
            **{feature + '_cosine': raw[feature] for feature in ['ingredients', 'tags', 'both']}}


def adaptive_scores(popularity, bpr, content, counts, *, gate, alpha, a, d,
                    popularity_weight=0.6):
    """Every candidate uses its own historical count; no labels or target index enter."""
    p = validate_scores(popularity)
    b, c = validate_scores(bpr, p.shape), validate_scores(content, p.shape)
    n = np.asarray(counts)
    if n.shape != p.shape or not np.isfinite(n).all() or (n < 0).any():
        raise ValueError('Historical counts must be finite, nonnegative, and match candidates.')
    if not np.isfinite([alpha, a, d, popularity_weight]).all() or a < 0 or not 0 <= popularity_weight <= 1:
        raise ValueError('Invalid calibration or warm-mixture parameter.')
    if gate == 'hard':
        g = (n > 0).astype(float)
    elif gate == 'smooth' and alpha > 0:
        g = n / (n + alpha)
    else:
        raise ValueError('Use hard or smooth gating with positive smooth alpha.')
    warm = popularity_weight * p + (1 - popularity_weight) * b
    return validate_scores(g * warm + (1 - g) * (a * c + d))


def score_config(parts, counts, config, feature='both', popularity_weight=0.6):
    return adaptive_scores(parts['popularity'], parts['bpr'],
        parts[feature + '_' + config['scaling']], counts,
        **{name: config[name] for name in ['gate', 'alpha', 'a', 'd']},
        popularity_weight=popularity_weight)


def parameter_grid():
    """Prespecified grid: 225 adaptive configurations, no development-set search."""
    gates = [('hard', 0.0)] + [('smooth', float(alpha)) for alpha in [1, 5, 20, 100]]
    # Cosines are typically smaller than percentiles, so their slope grid is wider.
    slopes = {'rank': [0.25, 0.5, 0.75, 1.0, 1.25], 'cosine': [0.5, 1.0, 2.0, 4.0]}
    offsets = [-0.25, 0.0, 0.25, 0.5, 0.65]
    return [dict(gate=gate, alpha=alpha, scaling=scaling, a=a, d=d)
            for gate, alpha in gates for scaling, values in slopes.items()
            for a in values for d in offsets]


def segment_masks(results):
    return {'All': np.ones(len(results), bool), 'Warm items': results.warm.to_numpy(),
            'Cold items': ~results.warm.to_numpy(),
            **{'History ' + band: results.hist_band.eq(band).to_numpy() for band in HIST_BANDS}}


def summarize(results, model):
    rows = []
    for segment, mask in segment_masks(results).items():
        subset = results.loc[mask]
        user = subset.groupby('user_id')[METRICS].mean()
        rows.append({'model': model, 'segment': segment, 'queries': len(subset), 'users': len(user),
                     **user.mean().to_dict()})
    return pd.DataFrame(rows)


def validation_row(results):
    table = summarize(results, 'candidate').set_index('segment')
    return {**table.loc['All', METRICS].to_dict(),
            'Warm HR@10': table.loc['Warm items', 'HR@10'],
            'Cold HR@10': table.loc['Cold items', 'HR@10']}


def select_configuration(grid, reference, budget, gate=None):
    """Maximum cold HR, then NDCG, HR, and a fixed parameter ordering."""
    eligible = grid.loc[(grid['HR@10'] >= reference['HR@10'] - budget) &
                        (grid['NDCG@10'] >= reference['NDCG@10'] - budget)]
    if gate is not None:
        eligible = eligible.loc[eligible.gate.eq(gate)]
    if eligible.empty:
        return None
    winner = eligible.sort_values(['Cold HR@10', 'NDCG@10', 'HR@10',
        'gate', 'scaling', 'alpha', 'a', 'd'],
        ascending=[False, False, False, True, True, True, True, True], kind='stable').iloc[0]
    return {name: (str(winner[name]) if name in ['gate', 'scaling'] else float(winner[name]))
            for name in ['gate', 'alpha', 'scaling', 'a', 'd']}


def freeze_selection(grid, reference, selections, controls, path):
    """Persist choices before development scores are loaded or evaluated."""
    payload = {'source_sha256': SOURCE_SHA256, 'helper_sha256': file_hash(__file__),
        'validation_candidates': CANDIDATE_HASHES['validation'],
        'validation_grid_sha256': hashlib.sha256(grid.to_csv(index=False).encode()).hexdigest(),
        'reference': reference, 'primary_budget': 0.0, 'secondary_budget': 0.005,
        'selections': selections, 'controls': controls, 'seed': SEED,
        'confirmation_year': 2012, 'confirmation_evaluated': False}
    frozen = {'payload': payload, 'sha256': canonical_hash(payload)}
    Path(path).write_text(json.dumps(frozen, indent=2))
    return frozen


def verify_freeze(frozen):
    if not isinstance(frozen, dict) or set(frozen) != {'payload', 'sha256'}:
        raise ValueError('Freeze validation selections before development evaluation.')
    if canonical_hash(frozen['payload']) != frozen['sha256']:
        raise ValueError('Frozen selection was changed.')
    if frozen['payload']['helper_sha256'] != file_hash(__file__):
        raise ValueError('Implementation changed after selection; rerun validation first.')
    if frozen['payload']['confirmation_evaluated']:
        raise ValueError('2012 evaluation is outside Phase 2.')


def shuffle_cold_content(content, counts, candidates, seed=SEED):
    """Permute scores only within each row's cold candidates, independent of column order.

    Sorted item IDs determine permutation order; labels and positive-item identity
    are not used. Warm scores and the multiset of cold scores are preserved.
    """
    values = validate_scores(content, candidates.shape).copy()
    for row in range(len(values)):
        indexes = np.flatnonzero(counts[row] == 0)
        if len(indexes) > 1:
            indexes = indexes[np.argsort(candidates[row, indexes], kind='stable')]
            seed_bytes = np.sort(candidates[row]).astype('<i8').tobytes() + int(seed).to_bytes(8, 'little')
            row_seed = int.from_bytes(hashlib.blake2b(seed_bytes, digest_size=8).digest(), 'little')
            order = np.random.default_rng(row_seed).permutation(len(indexes))
            values[row, indexes] = values[row, indexes[order]]
    return values


def cold_diagnostics(scores, counts, pairs):
    """Cold-only AUC and expected cold slots in top 10; main metrics remain mixed."""
    scores = validate_scores(scores)
    cold = counts == 0
    cold_negatives = cold[:, 1:].sum(axis=1)
    eligible = cold[:, 0] & (cold_negatives > 0)
    greater = ((scores[:, 1:] > scores[:, :1]) & cold[:, 1:]).sum(axis=1)
    equal = ((scores[:, 1:] == scores[:, :1]) & cold[:, 1:]).sum(axis=1)
    auc = np.full(len(scores), np.nan)
    auc[eligible] = 1 - (greater[eligible] + .5 * equal[eligible]) / cold_negatives[eligible]
    k = min(10, scores.shape[1])
    threshold = np.partition(scores, scores.shape[1] - k, axis=1)[:, -k:][:, 0]
    above = scores > threshold[:, None]
    tied = scores == threshold[:, None]
    slots = (above & cold).sum(axis=1) + (k - above.sum(axis=1)) * (
        (tied & cold).sum(axis=1) / tied.sum(axis=1))
    frame = pairs[['user_id']].copy()
    frame['cold_only_auc'] = auc
    frame['cold_top10_slots'] = slots
    return {'cold_auc_queries': int(eligible.sum()),
            'cold_auc_users': int(pairs.loc[eligible, 'user_id'].nunique()),
            'cold_only_AUC': float(frame.groupby('user_id').cold_only_auc.mean().mean()),
            'cold_top10_slots': float(frame.groupby('user_id').cold_top10_slots.mean().mean())}, frame


def paired_intervals(results, reference='Fixed hybrid', repeats=1000, seed=SEED):
    """Paired macro-user bootstrap for every model, metric, and reported segment."""
    rows = []
    baseline = results[reference]
    names = [name for name in results if name != reference]
    for segment, mask in segment_masks(baseline).items():
        base = baseline.loc[mask].groupby('user_id')[METRICS].mean()
        if base.empty:
            continue
        differences = []
        for name in names:
            result = results[name]
            assert result[['user_id', 'warm', 'hist_band']].equals(baseline[['user_id', 'warm', 'hist_band']])
            user = result.loc[mask].groupby('user_id')[METRICS].mean().reindex(base.index)
            differences.append((user - base).to_numpy())
        matrix = np.concatenate(differences, axis=1)
        rng = np.random.default_rng(seed)
        means = []
        for start in range(0, repeats, 25):
            indexes = rng.integers(len(base), size=(min(25, repeats-start), len(base)))
            means.append(matrix[indexes].mean(axis=1))
        low, high = np.percentile(np.concatenate(means), [2.5, 97.5], axis=0)
        point = matrix.mean(axis=0)
        for j, name in enumerate(names):
            for k, metric in enumerate(METRICS):
                col = j * len(METRICS) + k
                rows.append({'model': name, 'reference': reference, 'segment': segment,
                    'metric': metric, 'users': len(base), 'difference': point[col],
                    '95% low': low[col], '95% high': high[col]})
    return pd.DataFrame(rows)
