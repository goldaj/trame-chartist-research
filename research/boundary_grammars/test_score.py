"""A paired, class-imbalanced example with four unequally sized month blocks."""
import json
import unittest

import numpy as np

if __package__:
    from .score import summarize
else:
    from score import summarize


class ScoreTest(unittest.TestCase):
    def test_paired_blocks_and_strict_training_prior(self):
        months = np.array(["2020-01", "2020-02", "2021-01", "2021-02"], dtype="datetime64[M]")
        labels = ((0, 0, 1), (0, 1), (0, 1, 1, 1), (1, 0))
        y = np.array([value for block in labels for value in block], dtype=bool)
        t = np.concatenate([m.astype("datetime64[s]").astype(int) + np.arange(len(block)) * 3600
                            for m, block in zip(months, labels)])
        prior = np.full(len(y), .6)
        reference = np.full(len(y), .6)  # a tie calls non-up, even above 0.5
        perfect = np.where(y, .8, .2)
        result = summarize(t, y, prior, {"reference": reference, "ensemble": perfect, "blend": reference,
                                        "learned_dynamic": perfect, "learned_delayed": reference})
        json.dumps(result, allow_nan=False)
        self.assertEqual(result["scores"]["reference"]["ba"], .5)
        self.assertEqual(result["scores"]["reference"]["accuracy"], (~y).mean())
        self.assertEqual(result["scores"]["ensemble"]["ba"], 1.0)
        self.assertEqual(result["scores"]["ensemble"]["changed_vs_reference"], int(y.sum()))
        contrast = result["contrasts"]["ensemble_vs_reference"]
        self.assertEqual(contrast["ci95"], [.5, .5])
        self.assertEqual(contrast["lower_corrected"], .5)
        self.assertEqual(contrast["years_positive"], 2)
        self.assertEqual(contrast["corrections"], int(y.sum()))
        self.assertEqual(contrast["degradations"], 0)
        self.assertEqual(result["contrasts"]["blend_vs_reference"]["ci95"], [0.0, 0.0])
        self.assertEqual(result["bootstrap"]["valid"], 20000)
        delayed = result["contrasts"]["learned_dynamic_vs_learned_delayed"]
        self.assertEqual(delayed["family"], "delayed")
        self.assertEqual(delayed["lower_quantile"], .05 / 10)
        self.assertEqual(delayed["lower_corrected"], .5)

    def test_bootstrap_recomputes_class_denominators_after_resampling(self):
        # Five rich months contribute eight correctly called positives each;
        # five light months contribute one missed positive each. In a 10-month
        # draw K rich months occur with Binomial(10, .5) probability. Its
        # central interval is [2, 8], and the lower .05/24 quantile is 1.
        months = np.arange(np.datetime64("2020-01"), np.datetime64("2020-11"))
        labels, calls, stamps = [], [], []
        for i, month in enumerate(months):
            positives = 8 if i < 5 else 1
            labels.extend([True] * positives + [False])
            calls.extend([i < 5] * positives + [False])
            stamps.extend(month.astype("datetime64[s]").astype(int) + np.arange(positives + 1) * 3600)
        prior = np.full(len(labels), .5)
        result = summarize(stamps, labels, prior, {"reference": prior, "ensemble": calls})
        contrast = result["contrasts"]["ensemble_vs_reference"]
        np.testing.assert_allclose(contrast["ci95"], [.5 * 16 / 24, .5 * 64 / 66])
        self.assertAlmostEqual(contrast["lower_corrected"], .5 * 8 / 17)
        self.assertAlmostEqual(contrast["delta"], .5 * 40 / 45)

    def test_absent_class_in_some_draws(self):
        t = np.array(["2020-01-01", "2021-02-01"], dtype="datetime64[s]").astype(int)
        y = np.array([0, 1])
        prior = np.array([.5, .5])
        result = summarize(t, y, prior, {"reference": prior, "ensemble": y})
        self.assertEqual(result["contrasts"]["ensemble_vs_reference"]["years_compared"], 0)
        self.assertTrue(0 < result["bootstrap"]["valid"] < 20000)
        self.assertIsNone(result["scores"]["ensemble"]["by_year"]["2020"]["ba"])
        json.dumps(result, allow_nan=False)


if __name__ == "__main__":
    unittest.main()
