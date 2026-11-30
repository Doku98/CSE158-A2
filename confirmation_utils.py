"""One frozen 2012 confirmation; reuse audited definitions without changing Phase 2."""
from pathlib import Path
import json, time
import numpy as np
import pandas as pd
import advanced_utils as au

SELECTED = dict(gate='smooth', alpha=5., scaling='rank', a=.25, d=.65)
HARD = dict(gate='hard', alpha=0., scaling='rank', a=.25, d=.65)

def verify_protocol(path):
    frozen = json.loads(Path(path).read_text())
    p = frozen['payload']
    if au.canonical_hash(p) != frozen['sha256']:
        raise ValueError('Confirmation protocol changed.')
    if p['selected'] != SELECTED or p['hard_secondary'] != HARD:
        raise ValueError('Selected settings differ from Phase 2.')
    for name, digest in p['implementation_sha256'].items():
        if au.file_hash(Path(__file__).with_name(name)) != digest:
            raise ValueError('Implementation changed after freeze: '+name)
    return frozen

def split_confirmation(reviews):
    cutoff, end = pd.Timestamp('2012-01-01'), pd.Timestamp('2013-01-01')
    return reviews.loc[reviews.date.lt(cutoff)], reviews.loc[reviews.date.ge(cutoff) & reviews.date.lt(end)]

def check_candidates(context, history, period, ev):
    pairs, ids = ev['pairs'], ev['candidates']
    assert ids.shape == (len(pairs), 101)
    assert (ids[:,0] == pairs.item.to_numpy()).all()
    assert (np.diff(np.sort(ids, axis=1), axis=1)>0).all()
    assert history.date.lt('2012-01-01').all()
    assert pairs.date.ge('2012-01-01').all() and pairs.date.lt('2013-01-01').all()
    assert (context.ns['submitted_days'][ids] <= pairs.date.to_numpy()[:,None]).all()
    assert pairs.merge(history[['user_id','item']], on=['user_id','item']).empty
    assert pairs.groupby('user_id').size().le(5).all()
    assert pairs.user_id.isin(history.user_id).all()
    exclusions = pd.concat([history,period]).groupby('user_id').item.agg(set).to_dict()
    for user, rows in pairs.groupby('user_id').indices.items():
        assert not set(ids[rows,1:].ravel()) & exclusions[user]
    counts = np.bincount(history.item, minlength=context.ns['n_recipes'])
    ev['counts'] = counts[ids]
    assert np.array_equal(pairs.warm, ev['counts'][:,0]>0)

def run_confirmation(notebook, data_dir, cache_dir, protocol_path):
    started = time.perf_counter()
    frozen = verify_protocol(protocol_path)  # Before any 2012 experiment or data processing.
    out = Path(cache_dir) / 'confirmation_results'
    out.mkdir(parents=True, exist_ok=True)
    context = au.BaselineContext(notebook, data_dir, cache_dir)
    history, period = split_confirmation(context.ns['reviews'])
    ev = context.ns['build_eval_set'](history, period, seed=160)
    check_candidates(context, history, period, ev)
    manifest = {'protocol_sha256':frozen['sha256'], 'data':au.DATA_FILES,
        'versions':au.package_versions(), 'candidate_sha256':au.array_hash(ev['candidates']),
        'history_sha256':au.array_hash(history[['user_id','item']].to_numpy()),
        'history_dates_sha256':au.array_hash(history.date.to_numpy()),
        'query_sha256':au.array_hash(ev['pairs'][['user_id','item']].to_numpy()),
        'query_dates_sha256':au.array_hash(ev['pairs'].date.to_numpy()),
        'cutoff':'2012-01-01', 'feature':'both', 'history_cap':50}
    # JSON roundtrip ensures tuple/list equivalence on cache loads.
    manifest = json.loads(json.dumps(manifest))
    key = au.canonical_hash(manifest)
    payload, metadata = Path(cache_dir)/(key+'.npz'), Path(cache_dir)/(key+'.json')
    costs = {}
    hit = payload.exists() and metadata.exists()
    if hit:
        saved = json.loads(metadata.read_text())
        if saved['manifest'] != manifest or au.file_hash(payload) != saved['payload_sha256']:
            raise ValueError('Confirmation cache integrity mismatch.')
        with np.load(payload, allow_pickle=False) as archive:
            raw = {name:archive[name] for name in archive.files}
        for name, array in raw.items():
            assert au.array_hash(array) == saved['array_sha256'][name]
        costs = saved['original_component_seconds']
    else:
        raw = {}
        start = time.perf_counter()
        popularity = context.ns['fit_popularity'](history, pd.Timestamp('2012-01-01'), tau=730)
        raw['popularity'] = popularity[ev['candidates']]
        costs['popularity_fit_and_score'] = time.perf_counter()-start
        start = time.perf_counter()
        model = context.ns['BPRModel'](history, context.ns['n_recipes'], factors=64, reg=.001, seed=158)
        for _ in range(20):
            model.train_epoch()
        costs['bpr_fit'] = time.perf_counter()-start
        start = time.perf_counter()
        raw['bpr'] = model.score(ev['pairs'][['user_id']], ev['candidates'])
        assert (raw['bpr'][ev['counts']==0] == 0).all()
        costs['bpr_score'] = time.perf_counter()-start
        del model
        start = time.perf_counter()
        context._prepare_content()
        costs['content_dictionary_preparation'] = time.perf_counter()-start
        start = time.perf_counter()
        features = context.ns['fit_content_features']('both', pd.Timestamp('2012-01-01'))
        costs['content_fit'] = time.perf_counter()-start
        start = time.perf_counter()
        raw['both'] = context.ns['content_scores'](history, ev, features, history_cap=50)
        costs['content_score'] = time.perf_counter()-start
        del features
        np.savez_compressed(payload, **raw)
        saved = {'manifest':manifest, 'payload_sha256':au.file_hash(payload),
            'array_sha256':{n:au.array_hash(a) for n,a in raw.items()}, 'original_component_seconds':costs}
        metadata.write_text(json.dumps(saved, indent=2))
    for array in raw.values():
        au.validate_scores(array, ev['candidates'].shape)
    rank = context.ns['rank_scale']
    p,b,c = [rank(raw[n]) for n in ['popularity','bpr','both']]
    results, score_costs = {}, {}
    for name, cfg in [('Fixed hybrid',None), ('Smooth gate',SELECTED), ('Hard switch',HARD)]:
        start = time.perf_counter()
        scores = .6*p+.4*b if cfg is None else au.adaptive_scores(p,b,c,ev['counts'],
            **{k:cfg[k] for k in ['gate','alpha','a','d']})
        score_costs[name] = time.perf_counter()-start
        results[name] = au.evaluate_scores(scores,ev,context.ns['evaluate'],seed=158)
    table = pd.concat([au.summarize(r,n) for n,r in results.items()], ignore_index=True)
    start = time.perf_counter()
    ci = au.paired_intervals(results, repeats=1000, seed=158)
    costs['bootstrap'] = time.perf_counter()-start
    primary = ci.loc[ci.model.eq('Smooth gate') & ci.segment.eq('All') & ci.metric.isin(['HR@10','NDCG@10'])]
    confirmed = bool(len(primary)==2 and (primary['95% low']>0).all())
    record = {'protocol':frozen, 'cache':saved, 'cache_hit':hit, 'confirmed':confirmed,
        'decision':'Both co-primary lower 95% bounds exceed zero' if confirmed else 'Prespecified confirmation criterion not met',
        'runtime_seconds':time.perf_counter()-started, 'peak_memory_gib':au.peak_memory_gib(),
        'component_seconds':costs, 'combination_seconds':score_costs,
        'train_interactions':len(history), 'evaluation_year_interactions':len(period),
        'queries':len(ev['pairs']), 'users':int(ev['pairs'].user_id.nunique()),
        'candidate_sha256':manifest['candidate_sha256'], 'versions':au.package_versions()}
    table.to_csv(out/'confirmation_metrics.csv', index=False)
    ci.to_csv(out/'confirmation_intervals.csv', index=False)
    # Query-level metrics allow independent recomputation of aggregation and intervals.
    for name,r in results.items():
        r.to_csv(out/(name.lower().replace(' ','_')+'_queries.csv.gz'), index=False, compression='gzip')
    (out/'confirmation_record.json').write_text(json.dumps(record,indent=2))
    return table, ci, record
