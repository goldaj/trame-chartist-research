from types import ModuleType
import math

import numpy as np
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

PIN = "e5041c177f31f4f46d03eabd664e2c9ba9bf826f"
ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = os.environ.get("AGENT_TOOLKIT_DIR")


def blob(path):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", TOOLKIT, "cat-file", "blob", PIN + ":" + path],
        env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
    )


def entry(capability, path):
    catalog = json.loads(blob("catalog/capabilities.json"))
    if not any(item["id"] == capability and item["status"] == "available"
               and path in item["entrypoints"] for item in catalog["capabilities"]):
        raise ValueError(f"Missing pinned entry: {capability}")
    return blob(path)


sys.path.insert(0, str(ROOT))
from research.benchmark_synthetic.bootstrap import moving_block_interval
from research.p1b0_numerics.calibration import mc_replicate_crps, score_ensemble
from research.p1b0_numerics.rollout import empirical_crps


def module(capability, path):
    shared = ModuleType(Path(path).stem)
    exec(compile(entry(capability, path), path, "exec"), shared.__dict__)
    return shared


class ForecastParity(unittest.TestCase):
    def test_intervals(self):
        shared = module("ai-paired-block-uncertainty", "tools/ai/forecast-evaluation/paired_block.py")
        for gains, block, seed in (
            ([1.2] * 40, 5, 20),
            ([math.sin(i) for i in range(48)], 6, 123),
            ([0, -1] * 40, 8, 7),
        ):
            with self.subTest(seed=seed):
                kw = dict(block=block, seed=seed, resamples=300)
                self.assertEqual(moving_block_interval(gains, **kw),
                                 shared.moving_block_interval(gains, **kw))

    def test_ensemble(self):
        shared = module("ai-ensemble-calibration", "tools/ai/forecast-evaluation/ensemble_scores.py")
        for draws, obs, anchor in (
            ([1, 2, 3, 4, 5], 3, 2),
            ([100, 120, 125, 140], 110, 105),
            ([1.2, 1.3, 1.5], 10, 1.5),
        ):
            with self.subTest(observation=obs):
                self.assertEqual(empirical_crps(draws, obs), shared.empirical_crps(draws, obs))
                native = score_ensemble(draws, obs, anchor)
                native["crps_native_units"] = native.pop("crps_price_units")
                self.assertEqual(native, shared.score_ensemble(draws, obs, anchor))
        groups = [[1, 2, 3], [2, 3, 4], [1, 3, 5]]
        native = mc_replicate_crps(groups, 3)
        common = shared.mc_replicate_crps(groups, 3)
        for report in (native, common):
            self.assertTrue(report.pop("warning"))
        self.assertEqual(native, common)
        with self.assertRaises(ValueError):
            shared.score_ensemble([1, np.nan], 2, 1)


if __name__ == "__main__":
    if not TOOLKIT:
        sys.exit("Set AGENT_TOOLKIT_DIR to a trusted local clone")
    unittest.main(verbosity=2)
