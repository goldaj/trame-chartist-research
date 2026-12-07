"""Offline invariants for the train-only latent-state boundary grammar."""
import unittest

import numpy as np
import pandas as pd

from research.boundary_grammars import grammar_learned as model, grammar_threads


def candles(count, seed=209):
    rng = np.random.default_rng(seed)
    close = 100 * np.exp(np.cumsum(rng.normal(0, .009, count)))
    opened = np.r_[close[0], close[:-1]]
    wick = rng.uniform(.001, .015, count)
    return pd.DataFrame({"open": opened, "close": close,
                         "high": np.maximum(opened, close) * (1 + wick),
                         "low": np.minimum(opened, close) / (1 + wick)})


def run_fold(frame, last, flat_labels=False):
    origin = np.arange(last + 1)
    train = (origin >= 12) & (origin <= 178)
    test = (origin >= 183) & (origin % 5 != 2)
    labels = np.zeros(train.sum(), dtype=int) if flat_labels else (origin[train] % 7 < 3)
    diagnostics = {}
    probabilities = model.fold_predict(frame, origin, train, test, labels, diagnostics)
    return probabilities, diagnostics, origin[test]


class LearnedGrammarTests(unittest.TestCase):
    def test_forward_filter_equals_sequential_bayes_at_every_step(self):
        rng = np.random.default_rng(508)
        transition = np.array([[.7, .2, .1], [.2, .5, .3], [.1, .1, .8]])
        emissions = rng.uniform(.1, 1, (3, 6))
        emissions /= emissions.sum(axis=1, keepdims=True)
        symbols = rng.integers(0, 6, size=199)  # crosses several scan block boundaries
        prior = np.array([.1, .2, .7])
        state = prior
        expected = []
        for i, symbol in enumerate(symbols):
            state = (state @ transition if i else state) * emissions[:, symbol]
            state /= state.sum()
            expected.append(state.copy())
        actual = model._filtered(symbols, transition, emissions, prior)
        np.testing.assert_allclose(actual, expected, atol=1e-13, rtol=1e-13)
        np.testing.assert_allclose(actual.sum(axis=1), np.ones(len(symbols)), atol=1e-13)

    def test_added_test_bars_cannot_change_prior_predictions_or_fitted_parameters(self):
        frame = candles(363)
        short, short_diag, _ = run_fold(frame.iloc[:251], 250)
        long, long_diag, _ = run_fold(frame, 360)
        for name in ("learned", "fixed", "fixed_transition", "delayed"):
            np.testing.assert_allclose(short[name], long[name][:len(short[name])],
                                       rtol=1e-12, atol=1e-12)
            for key in ("hmm_initial_sha256", "hmm_fit_sha256", "hmm_filter_sha256",
                        "decoder_sha256", "scaler_sha256"):
                self.assertEqual(short_diag[name][key], long_diag[name][key], (name, key))

    def test_changing_heldout_prices_leaves_training_state_and_past_predictions_intact(self):
        frame = candles(361)
        changed = frame.copy()
        changed.iloc[253:] = candles(len(frame) - 253, seed=97).to_numpy()
        before, diag, test_positions = run_fold(frame, 360)
        after, changed_diag, _ = run_fold(changed, 360)
        for name in before:
            for key in ("hmm_fit_sha256", "hmm_filter_sha256", "decoder_sha256", "scaler_sha256"):
                self.assertEqual(diag[name][key], changed_diag[name][key])
            mask = test_positions < 253
            np.testing.assert_allclose(before[name][mask], after[name][mask], atol=1e-12)
        self.assertEqual(diag["learned"]["hmm_filter_sha256"], diag["fixed"]["hmm_filter_sha256"])
        self.assertNotEqual(diag["learned"]["hmm_filter_sha256"],
                            diag["fixed_transition"]["hmm_filter_sha256"])

    def test_delayed_hmm_moves_only_true_changes_and_reads_current_posterior(self):
        post = np.repeat([[.7, .2, .1], [.2, .7, .1], [.1, .2, .7]], [4, 7, 51], axis=0)
        x, cuts = model._representation(post, periodic=False, lag=31)
        np.testing.assert_array_equal(np.flatnonzero(cuts), [0, 35, 42])
        np.testing.assert_array_equal(x[:, :3], post)
        for row, first in [(15, 0), (35, 35), (47, 42)]:
            np.testing.assert_allclose(x[row, 3:6], post[first:row + 1].mean(axis=0))
            np.testing.assert_allclose(x[row, 6:9], post[row] - post[first])
        _, diagnostics, _ = run_fold(candles(321), 320)
        self.assertEqual(diagnostics["learned"]["hmm_filter_sha256"],
                         diagnostics["delayed"]["hmm_filter_sha256"])

    def test_delayed_zone_identifiers_assign_present_bar_to_older_thread(self):
        # Actual band IDs A B A B A A. After lag=2 assignments are A A A B A B.
        frame = pd.DataFrame({"close": [100., 106., 100., 106., 100., 100.]})
        x = grammar_threads.encode_delayed(frame, lag=2)
        np.testing.assert_array_equal(x["visit_length_bin"], [1, 2, 3, 1, 1, 1])
        np.testing.assert_array_equal(x["is_return"], [0, 0, 0, 0, 1, 1])
        np.testing.assert_array_equal(x["current_step"], [1, 2, 0, 2, 0, 1])
        self.assertEqual(x.iloc[5]["local_step"], 0)  # 100 vs last B thread price 106
        pd.testing.assert_frame_equal(grammar_threads.encode_delayed(frame, 0), grammar_threads.encode(frame))
        pd.testing.assert_frame_equal(grammar_threads.encode_delayed(frame.iloc[:4], 2), x.iloc[:4])
        default = grammar_threads.encode_delayed(frame)
        np.testing.assert_array_equal(default["visit_length_bin"], np.arange(1, 7))

    def test_flat_series_and_single_training_class_have_finite_probabilities(self):
        frame = pd.DataFrame(np.ones((270, 4)), columns=["open", "close", "high", "low"])
        for only_one_class in (True, False):
            result, _, _ = run_fold(frame, 268, flat_labels=only_one_class)
            for p in result.values():
                self.assertTrue(np.isfinite(p).all())
                self.assertTrue(np.all((p > 0) & (p < 1)))

    def test_fixed_control_changes_only_cuts_and_features_derived_from_them(self):
        post = np.repeat([[.7, .2, .1], [.2, .7, .1], [.1, .2, .7]], [4, 7, 5], axis=0)
        learned, adaptive_cuts = model._representation(post, periodic=False)
        fixed, fixed_cuts = model._representation(post, periodic=True)
        np.testing.assert_array_equal(np.flatnonzero(adaptive_cuts), [0, 4, 11])
        np.testing.assert_array_equal(np.flatnonzero(fixed_cuts), [0, 6, 12])
        np.testing.assert_array_equal(learned[:, :3], fixed[:, :3])
        np.testing.assert_array_equal(fixed[fixed_cuts, 6:9], np.zeros((3, 3)))
        np.testing.assert_array_equal(learned[adaptive_cuts, 6:9], np.zeros((3, 3)))
        _, diag, chosen = run_fold(candles(310), 305)
        self.assertEqual(diag["fixed"]["n_boundaries"], int((chosen % 6 == 0).sum()))
        self.assertEqual(diag["fixed"]["n_test"], len(chosen))


if __name__ == "__main__":
    unittest.main()
