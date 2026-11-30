"""Focused safeguards for the new scoring and evaluation layer.

Run from this directory with: python -m unittest -v test_advanced_models
No datasets or training are needed for these tests.
"""
from pathlib import Path
import unittest

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

import advanced_utils as au


class AdvancedModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base, _ = au.load_definitions(Path(__file__).with_name('models.ipynb'))

    def example(self, width=11):
        pairs = pd.DataFrame({'user_id': [1, 1, 2], 'warm': [True, False, True],
                              'hist_band': ['1', '1', '2-4']})
        return {'pairs': pairs, 'candidates': np.tile(np.arange(width), (3, 1))}

    def test_invalid_scores_fail_before_metrics(self):
        ev = self.example()
        for value in [np.nan, np.inf, -np.inf]:
            with self.assertRaises(ValueError):
                au.evaluate_scores(np.full((3, 11), value), ev, self.base['evaluate'])
        with self.assertRaises(ValueError):
            au.evaluate_scores(np.zeros((3, 12)), ev, self.base['evaluate'])
        with self.assertRaises(ValueError):
            au.validate_scores(np.ones((3, 1)))

    def test_auc_uses_actual_candidate_width(self):
        for width in [2, 7, 101, 201]:
            ev = self.example(width)
            scores = np.random.default_rng(10).integers(0, 4, (3, width))
            result = au.evaluate_scores(scores, ev, self.base['evaluate'])
            for row in range(3):
                labels = np.r_[1, np.zeros(width-1)]
                self.assertAlmostEqual(result.AUC.iloc[row], roc_auc_score(labels, scores[row]))
        self.assertEqual(self.base['N_NEG'], 100)

    def test_original_hundred_negative_metrics_and_ties_are_preserved(self):
        ev = self.example(101)
        scores = np.random.default_rng(42).integers(-2, 3, (3, 101)).astype(float)
        original = self.base['evaluate'](lambda p, c: scores, ev)
        wrapped = au.evaluate_scores(scores, ev, self.base['evaluate'])
        pd.testing.assert_frame_equal(original, wrapped)
        pd.testing.assert_frame_equal(wrapped, au.evaluate_scores(scores, ev, self.base['evaluate']))

    def test_candidate_and_query_permutations_do_not_change_scores(self):
        rng = np.random.default_rng(5)
        raw = [rng.normal(size=(3, 11)) for _ in range(3)]
        parts = [self.base['rank_scale'](v) for v in raw]
        counts = rng.integers(0, 5, (3, 11))
        perm = rng.permutation(11)
        rows = [2, 0, 1]
        for gate, alpha in [('hard', 0), ('smooth', 5)]:
            kwargs = dict(gate=gate, alpha=alpha, a=.5, d=.25)
            expected = au.adaptive_scores(*parts, counts, **kwargs)
            changed = au.adaptive_scores(
                *[self.base['rank_scale'](v[rows][:, perm]) for v in raw],
                counts[rows][:, perm], **kwargs)
            np.testing.assert_allclose(changed, expected[rows][:, perm], rtol=0, atol=1e-15)
        # The scorer accepts candidate signals/counts, not a positive label or status.
        with self.assertRaises(TypeError):
            au.adaptive_scores(*parts, counts, gate='hard', alpha=0, a=1, d=0, positive_index=0)

    def test_gate_is_candidate_level(self):
        p = np.array([[.1, .7, .9]])
        b = np.array([[.2, .6, .8]])
        c = np.array([[.9, .4, .2]])
        n = np.array([[0, 1, 20]])
        warm = .6*p + .4*b
        hard = au.adaptive_scores(p, b, c, n, gate='hard', alpha=0, a=.5, d=.1)
        np.testing.assert_allclose(hard, [[.55, warm[0, 1], warm[0, 2]]])
        smooth = au.adaptive_scores(p, b, c, n, gate='smooth', alpha=5, a=.5, d=.1)
        g = n/(n+5)
        np.testing.assert_allclose(smooth, g*warm+(1-g)*(.5*c+.1))
        with self.assertRaises(ValueError):
            au.adaptive_scores(p, b, c, -n, gate='hard', alpha=0, a=1, d=0)

    def test_shuffle_preserves_exposure_and_is_column_independent(self):
        rng = np.random.default_rng(5)
        c = rng.random((3, 21))
        n = rng.integers(0, 2, (3, 21))
        ids = np.tile(np.arange(21), (3, 1))
        shuffled = au.shuffle_cold_content(c, n, ids)
        perm = rng.permutation(21)
        reordered = au.shuffle_cold_content(c[:, perm], n[:, perm], ids[:, perm])
        np.testing.assert_array_equal(reordered, shuffled[:, perm])
        np.testing.assert_array_equal(c[n > 0], shuffled[n > 0])
        for row in range(3):
            np.testing.assert_array_equal(np.sort(c[row, n[row] == 0]), np.sort(shuffled[row, n[row] == 0]))
        pairs = self.example()['pairs']
        before, _ = au.cold_diagnostics(c, n, pairs)
        after, _ = au.cold_diagnostics(shuffled, n, pairs)
        self.assertAlmostEqual(before['cold_top10_slots'], after['cold_top10_slots'])

    def test_selection_enforces_both_constraints_and_fixed_tie_order(self):
        grid = pd.DataFrame([
            dict(gate='hard', alpha=0, scaling='rank', a=1, d=d,
                 **{'HR@10': hr, 'NDCG@10': ndcg, 'Cold HR@10': cold})
            for d, hr, ndcg, cold in [(0, .6, .4, .1), (.25, .599, .4, .3), (.5, .6, .399, .4)]])
        ref = {'HR@10': .6, 'NDCG@10': .4}
        self.assertEqual(au.select_configuration(grid, ref, 0)['d'], 0)
        self.assertEqual(au.select_configuration(grid, ref, .005)['d'], .5)
        self.assertIsNone(au.select_configuration(grid.iloc[1:], ref, 0))
        pd.testing.assert_series_equal(
            pd.Series(au.select_configuration(grid, ref, .005)),
            pd.Series(au.select_configuration(grid.iloc[::-1], ref, .005)))

    def test_confirmation_is_not_available(self):
        context = object.__new__(au.BaselineContext)
        with self.assertRaises(ValueError):
            context.period('2012')
        with self.assertRaises(ValueError):
            au.verify_freeze(None)


if __name__ == '__main__':
    unittest.main()
