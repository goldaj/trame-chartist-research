"""Synthetic timing, alignment, coverage and fallback contracts for intrabar geometry."""
import unittest

import numpy as np
import pandas as pd

from research.boundary_grammars import grammar_geometry, intrabar


def five_minute_fixture():
    index = pd.date_range("2004-02-02 00:45", periods=204, freq="5min", tz="UTC")
    rng = np.random.default_rng(911)
    close = np.exp(5 + np.cumsum(rng.normal(0, .006, len(index))))
    op = np.r_[close[0], close[:-1]]
    fine = pd.DataFrame({"open": op, "high": np.maximum(op, close) * 1.002,
                         "low": np.minimum(op, close) * .999, "close": close,
                         "volume": np.ones(len(index))}, index=index)
    native = fine.resample("h", label="right", closed="right").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"})
    return native.loc[native.index <= fine.index[-1]], fine


class IntrabarContracts(unittest.TestCase):
    def test_exact_5minute_aggregation_skips_partial_minute_buckets(self):
        idx = pd.date_range("2000-04-09 23:55", periods=18, freq="min", tz="UTC")
        op = np.arange(len(idx), dtype=float) + 100
        minute = pd.DataFrame(dict(open=op, high=op+0.7, low=op-.2, close=op+.3,
                                   volume=1+np.arange(len(idx))), index=idx)
        minute = minute.drop(idx[7])  # destroys the 00:00--00:05 interval
        result = intrabar.aggregate_five_minutes(minute)
        expected = pd.DatetimeIndex([idx[0] + pd.Timedelta(minutes=5), idx[14] + pd.Timedelta(minutes=1)])
        self.assertEqual(result.index.tolist(), expected.tolist())
        np.testing.assert_allclose(result[["open", "high", "low", "close", "volume"]],
                                   [[100, 104.7, 99.8, 104.3, 15],
                                    [110, 114.7, 109.8, 114.3, 65]])
        # A truncated tail never changes a previous complete UTC bin.
        trimmed = intrabar.aggregate_five_minutes(minute.iloc[:-2])
        np.testing.assert_allclose(trimmed, result)

    def test_sixty_fourth_bar_is_first_eligible_and_exact_close_must_match(self):
        native, fine = five_minute_fixture()
        # Pick the exact 63rd and 64th closed sub-candles as artificial origins.
        sample = fine.iloc[[62, 63, 75, 87]].copy()
        sample.iloc[2, sample.columns.get_loc("close")] *= np.exp(.00008)
        sample.iloc[3, sample.columns.get_loc("close")] *= np.exp(.00012)
        mats, mask = intrabar.fine_matrices(sample, fine, 300)
        np.testing.assert_array_equal(mask, [False, True, True, False])
        self.assertEqual(set(mats), {"dynamic", "fixed", "delayed"})
        for m in mats.values():
            self.assertEqual(m.shape, (4, 22))
            self.assertTrue(np.isfinite(m[mask]).all())
        # Prior final five-minute close is stale here, even if its price matches.
        later = sample.iloc[[1]].copy()
        later.index += pd.Timedelta(minutes=1)
        _, good = intrabar.fine_matrices(later, fine, 300)
        self.assertFalse(good[0])

    def test_gap_restarts_all_corridors_and_their_warmup(self):
        _, fine = five_minute_fixture()
        hole = 64
        interrupted = fine.drop(fine.index[hole])
        starts = hole + 1
        positions = [hole, starts, starts+62, starts+63, starts+67, starts+94]
        sample = fine.iloc[positions]
        mats, good = intrabar.fine_matrices(sample, interrupted, 300)
        np.testing.assert_array_equal(good, [False, False, False, True, True, True])
        isolated, isolated_good = intrabar.fine_matrices(sample.iloc[3:], fine.iloc[starts:], 300)
        self.assertTrue(isolated_good.all())
        for arm in mats:
            np.testing.assert_allclose(mats[arm][good], isolated[arm], rtol=0, atol=0)

    def test_fine_inputs_cut_off_at_each_native_close_including_delayed_schedule(self):
        native, fine = five_minute_fixture()
        mats, covered = intrabar.fine_matrices(native, fine, 300)
        eligible = native.index[covered]
        self.assertGreater(len(eligible), 3)
        # Closed sub-candles include the one whose end equals the origin.
        expected = {"dynamic": grammar_geometry.encode(fine),
                    "fixed": grammar_geometry.encode_fixed(fine),
                    "delayed": grammar_geometry.encode_delayed(fine, lag=31)}
        for arm in expected:
            np.testing.assert_allclose(mats[arm][covered], expected[arm].loc[eligible],
                                       rtol=1e-11, atol=1e-12)
        self.assertTrue(np.any(np.abs(mats["delayed"][covered] - mats["dynamic"][covered]) > 1e-8))
        stop = eligible[2]
        early = native.loc[:stop]
        prefix, prefix_good = intrabar.fine_matrices(early, fine.loc[:stop], 300)
        for arm in mats:
            np.testing.assert_array_equal(prefix_good, covered[:len(early)])
            np.testing.assert_allclose(prefix[arm][prefix_good], mats[arm][:len(early)][prefix_good])

    def test_every_fine_arm_reuses_native_probability_at_uncovered_origins(self):
        rng = np.random.default_rng(380)
        n = 185
        native = rng.normal(size=(n, 22))
        fine = {arm: rng.normal(size=(n, 22)) for arm in ("dynamic", "fixed", "delayed")}
        coverage = np.arange(n) % 3 != 0
        for m in fine.values():
            m[~coverage] = np.nan
        y = (native[:, 1] > 0).astype(int)
        train = np.arange(n) < 126
        test = np.arange(n) > 134
        pred, _ = intrabar.fit_arms(native, fine, coverage, y, train, test)
        self.assertEqual(set(pred), {"native", "fine", "joint_dynamic", "joint_fixed", "joint_delayed"})
        no_data = ~coverage[test]
        expected = grammar_geometry.predict(native[train], y[train], native[test])
        np.testing.assert_array_equal(pred["native"], expected)
        for name, p in pred.items():
            self.assertEqual(len(p), test.sum(), name)
            self.assertTrue(np.isfinite(p).all(), name)
            np.testing.assert_array_equal(p[no_data], expected[no_data], err_msg=name)


if __name__ == "__main__":
    unittest.main()
