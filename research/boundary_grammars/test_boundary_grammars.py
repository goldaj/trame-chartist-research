"""Offline contracts and hand-computed examples for the boundary-grammar study."""
import unittest

import numpy as np
import pandas as pd

from research.boundary_grammars import (
    grammar_clocks, grammar_geometry, grammar_phrases, grammar_threads,
)


GRAMMARS = (grammar_geometry, grammar_phrases, grammar_clocks, grammar_threads)


def candles(close, volume=None, spread=0.002):
    close = np.asarray(close, dtype=float)
    opens = np.r_[close[0], close[:-1]]
    return pd.DataFrame(
        {
            "open": opens,
            "high": np.maximum(opens, close) * (1 + spread),
            "low": np.minimum(opens, close) * (1 - spread),
            "close": close,
            "volume": np.ones(len(close)) if volume is None else volume,
        },
        index=pd.date_range("2001-01-01", periods=len(close), freq="h", tz="UTC"),
    )


class BoundaryGrammarContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = np.random.default_rng(112358)
        changes = rng.normal(0, 0.009, 420)
        changes[24:60] = 0
        changes[201:217] += 0.025
        cls.bars = candles(np.exp(4.3 + np.cumsum(changes)), rng.lognormal(2, 1, 420))

    def test_decision_features_equal_on_prefix(self):
        # This checks every decision up to the cut, not just the boundary row.
        for grammar in GRAMMARS:
            for encoder in (grammar.encode, grammar.encode_fixed):
                with self.subTest(grammar=grammar.__name__, encoder=encoder.__name__):
                    features = encoder(self.bars)
                    pd.testing.assert_index_equal(features.index, self.bars.index)
                    self.assertTrue(features.columns.is_unique)
                    self.assertFalse(np.isinf(features.to_numpy(dtype=float)).any())
                    for end in (57, 219, 343):
                        prefix = encoder(self.bars.iloc[:end])
                        pd.testing.assert_frame_equal(prefix, features.iloc[:end])

    def test_fixed_control_preserves_schema_changes_segmentation(self):
        for grammar in GRAMMARS:
            with self.subTest(grammar=grammar.__name__):
                dynamic = grammar.encode(self.bars)
                periodic = grammar.encode_fixed(self.bars, bars=6)
                other_period = grammar.encode_fixed(self.bars, bars=11)
                pd.testing.assert_index_equal(dynamic.columns, periodic.columns)
                pd.testing.assert_index_equal(dynamic.index, periodic.index)
                self.assertFalse(dynamic.equals(periodic))
                self.assertFalse(other_period.equals(periodic))

    def test_delayed_clocks_and_corridors_replay_the_event_calendar(self):
        for grammar in (grammar_clocks, grammar_geometry):
            natural = grammar.encode(self.bars)
            for lag in (3, 31, len(self.bars) + 1):
                with self.subTest(grammar=grammar.__name__, lag=lag):
                    delayed = grammar.encode_delayed(self.bars, lag)
                    pd.testing.assert_index_equal(natural.columns, delayed.columns)
                    pd.testing.assert_frame_equal(
                        grammar.encode_delayed(self.bars.iloc[:210], lag), delayed.iloc[:210]
                    )
                    if grammar is grammar_clocks:
                        expected = natural.clause_end.shift(lag, fill_value=0)
                        np.testing.assert_array_equal(delayed.clause_end, expected)
                    else:
                        for scale in ("fine", "coarse"):
                            actual = np.isclose(np.expm1(delayed[scale + "_log_age"]), 1)
                            # Bar 2 is always the first return after initialization.
                            # A forced break can be neutral, so inspect the age reset.
                            actual[:3] = False
                            cut = natural[scale + "_break_side"].fillna(0).ne(0)
                            expected = cut.shift(lag, fill_value=False)
                            np.testing.assert_array_equal(actual, expected)

    def test_replayed_boundaries_describe_the_current_bar(self):
        start = self.bars.iloc[:210]
        changed = start.copy()
        changed.loc[changed.index[-1], "close"] *= 1.05
        changed.loc[changed.index[-1], "high"] *= 1.05
        for grammar in (grammar_clocks, grammar_geometry):
            with self.subTest(grammar=grammar.__name__):
                before = grammar.encode_delayed(start)
                after = grammar.encode_delayed(changed)
                pd.testing.assert_frame_equal(before.iloc[:-1], after.iloc[:-1])
                self.assertFalse(before.iloc[-1].equals(after.iloc[-1]))

    def test_phrase_delayed_calendar_keeps_the_present_letters(self):
        current = grammar_phrases.encode(self.bars)
        delayed = grammar_phrases.encode_delayed(self.bars)
        expected = current.boundary.shift(31, fill_value=0)
        np.testing.assert_array_equal(expected, delayed.boundary)
        np.testing.assert_array_equal(current.letter, delayed.letter)
        pd.testing.assert_frame_equal(
            delayed.iloc[:215], grammar_phrases.encode_delayed(self.bars.iloc[:215])
        )

    def test_probabilities_and_prediction_batch_independence(self):
        # Fit at bar 300. The final training label at index 298 uses close[299].
        future_up = (self.bars.close.shift(-1) > self.bars.close).astype(int).to_numpy()
        for grammar in GRAMMARS:
            for encoder in (grammar.encode, grammar.encode_fixed):
                with self.subTest(grammar=grammar.__name__, encoder=encoder.__name__):
                    features = encoder(self.bars).fillna(0).to_numpy(dtype=float)
                    train = features[:299]
                    labels = future_up[:299]
                    test = features[300:]
                    p = np.asarray(grammar.predict(train, labels, test))
                    self.assertEqual(p.shape, (len(test),))
                    self.assertTrue(np.isfinite(p).all())
                    self.assertTrue(((p >= 0) & (p <= 1)).all())
                    rows = [111, 2, 39, 2]
                    small_batch = grammar.predict(train, labels, test[rows])
                    np.testing.assert_allclose(small_batch, p[rows], rtol=1e-10, atol=1e-10)


class BoundaryGrammarExamples(unittest.TestCase):
    def test_reentry_resumes_the_previous_price_band(self):
        # In band zero the close rises from 0.75 to 0.95 band widths during
        # its absence, even though the immediate move from band one is down.
        levels = np.array([0.15, 0.75, 1.20, 1.65, 0.95])
        bars = candles(np.exp(levels * np.log1p(0.008)))
        features = grammar_threads.encode(bars)
        np.testing.assert_array_equal(features.is_return, [0, 0, 0, 0, 1])
        row = features.iloc[-1]
        self.assertEqual(row.current_step, 0)
        self.assertEqual(row.local_step, 2)
        self.assertEqual(row.previous_visits, 1)
        self.assertEqual(row.last_exit_side, 2)
        fixed = grammar_threads.encode_fixed(candles(np.ones(12)), bars=2)
        np.testing.assert_array_equal(np.flatnonzero(fixed.is_return), [8, 10])

    def test_corridor_breaks_only_when_the_jump_is_observed(self):
        flat = np.full(20, 100.0)
        for sign in (1, -1):
            with self.subTest(sign=sign):
                close = np.r_[flat, flat * np.exp(0.12 * sign)]
                features = grammar_geometry.encode(candles(close))
                for level in ("fine", "coarse"):
                    breaks = features[level + "_break_side"]
                    np.testing.assert_array_equal(breaks.iloc[1:20], np.zeros(19))
                    self.assertEqual(breaks.iloc[20], sign)
                    self.assertAlmostEqual(np.expm1(features[level + "_log_age"].iloc[20]), 1)

    def test_periodic_corridor_has_the_declared_two_clocks(self):
        features = grammar_geometry.encode_fixed(candles(np.full(60, 100.0)), bars=4)
        for level, period in (("fine", 4), ("coarse", 12)):
            ages = np.expm1(features[level + "_log_age"].to_numpy()[2:])
            np.testing.assert_allclose(ages, 1 + np.arange(len(ages)) % period)

    def test_constant_clock_ties_and_quiet_market(self):
        bars = candles(np.full(24, 100.0))
        features = grammar_clocks.encode(bars)
        np.testing.assert_array_equal(np.flatnonzero(features.clause_end), [7, 15, 23])
        first = ["live_first_bars", "live_first_volume", "live_first_range"]
        np.testing.assert_array_equal(features.loc[bars.index[7], first], np.ones(3))
        np.testing.assert_array_equal(
            np.flatnonzero(grammar_clocks.encode_fixed(bars, bars=6).clause_end), [5, 11, 17, 23]
        )
        idle = candles(np.full(32, 100.0), volume=np.zeros(32), spread=0)
        self.assertFalse(grammar_clocks.encode(idle).clause_end.any())

    def test_phrase_memory_only_updates_on_closed_phrases(self):
        # Four upward letters then four downward letters. The forced clock
        # exposes both completed direction tokens and the one-phrase delay.
        close = np.exp(4 + np.array([0, 1, 2, 3, 4, 3, 2, 1, 0]) * 0.02)
        features = grammar_phrases.encode_fixed(candles(close), bars=4)
        np.testing.assert_array_equal(features.letter.iloc[1:], [2] * 4 + [0] * 4)
        np.testing.assert_array_equal(np.flatnonzero(features.boundary), [4, 8])
        self.assertEqual(features.last_balance.iloc[3], 5)  # initial sentinel
        np.testing.assert_array_equal(features.last_balance.iloc[4:8], [4] * 4)
        self.assertEqual(features.last_balance.iloc[8], 0)
        self.assertEqual(features.penultimate_balance.iloc[8], 4)


if __name__ == "__main__":
    unittest.main()
