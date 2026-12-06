"""Run independent research unittest suites without a market campaign.

Run each directory in a separate process to avoid same-named test modules.
The one existing public-D1 integration test is excluded because it parses
the entire CSV (including reserved 2026 rows). Run only with explicit
research authorization. No discovery of archived experiment scripts.
"""
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
EXCLUDED = "test_public_data.PublicBTCDataTests.test_vendored_2012_daily_identity_and_complete_range"
# This subprocess discovers other offline tests in research/data, but
# verifies that the deliberately excluded test still exists.
DATA_TESTS = """
import sys, unittest
loader = unittest.TestLoader()
suite = loader.discover("research/data", pattern="test_*.py")
excluded = sys.argv[1]
def flatten(node):
    if isinstance(node, unittest.TestSuite):
        for item in node:
            yield from flatten(item)
    else:
        yield node
tests = list(flatten(suite))
skip = [t for t in tests if t.id() == excluded]
if len(skip) != 1:
    raise SystemExit("reserved-data test exclusion must be reviewed")
print("Excluded reserved-data integration test:", excluded, flush=True)
selected = [t for t in tests if t.id() != excluded]
if not selected:
    raise SystemExit("no offline data tests")
result = unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(selected))
raise SystemExit(0 if result.wasSuccessful() else 1)
"""


def main():
    suites = sorted({p.parent for p in RESEARCH.glob("*/test_*.py")})
    if not suites:
        raise SystemExit("no research test suites discovered")
    root_tests = sorted(RESEARCH.glob("test_*.py"))
    jobs = [
        (p.relative_to(ROOT).as_posix(), [sys.executable, "-m", "unittest",
         "research." + p.stem, "-v"], ROOT)
        for p in root_tests
    ]
    for suite in suites:
        rel = suite.relative_to(ROOT).as_posix()
        if suite.name == "data":
            cmd = [sys.executable, "-c", DATA_TESTS, EXCLUDED]
        elif suite.name in {"s3r_btc", "s3r_ratios", "s3r_synthetic"}:
            # Keep relative imports resolvable in the S3-R test packages.
            cmd = [sys.executable, "-m", "unittest", "discover",
                   "-s", rel, "-t", ".", "-p", "test_*.py", "-v"]
        else:
            cmd = [sys.executable, "-m", "unittest", "discover",
                   "-s", rel, "-p", "test_*.py", "-v"]
        jobs.append((rel, cmd, ROOT))
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT)
    env["OMP_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    failures = []
    with TemporaryDirectory(prefix="trame-fixture-cache-") as isolated:
        # Never inherit the user's real Bitcoin cache in a fixture suite.
        env["TRAME_BTC_CACHE_DIR"] = isolated
        for label, cmd, cwd in jobs:
            print("\n=== " + label + " ===", flush=True)
            try:
                result = subprocess.run(cmd, cwd=cwd, env=env, timeout=600)
                if result.returncode:
                    failures.append((label, result.returncode))
            except subprocess.TimeoutExpired:
                failures.append((label, "timeout"))
    print(f"\n{len(jobs)-len(failures)}/{len(jobs)} suites passed; failed: {failures}")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
