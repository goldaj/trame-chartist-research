# BTC J+1: overnight reverse repo did not help this historical pilot

Training is the unchanged 366 days in 2020; monitoring is the same 365 TWIN days in 2021. TWIN achieves 55.698% balanced accuracy. The point-in-time assumption is deliberately conservative but unverified: the 496 same-update-date regular observations use the synthetic clock described in the protocol, not an authenticated first print. This is a retrospective sensitivity result, not a confirmed signal.

| Candidate | Balanced accuracy | Corrections / new errors |
|---|---:|---:|
| Original TWIN | 55.698% | 0 / 0 |
| Availability only | 55.444% | 1 / 2 |
| ON RRP rolling rank | 53.975% | 17 / 24 |
| Same token delayed another 7 days | 53.132% | 18 / 28 |

The ON RRP candidate trails TWIN by 1.723 points; the paired weekly interval is [−4.779,+1.341] and both half-year comparisons are negative. The synthetic-clock rank was available at all 365 monitor predictions under the chosen age cap. There is no reason to retain this token or to choose a new lag by this sample. Compare data audit [here](../../../research/macro/20261217_on_rrp_last_updated_audit.md).

Run the official-API downloader separately, then `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py source.csv DAILY_BANK.npz`. Only 2020/21 are requested. The observed local CSV checksum was `241fdccc66390df3d3e1b7bb60a180d7471fa3d20c19372b709397945b7eaa1a`; row order for same-date irregular duplicate operations can affect that checksum without affecting the filtered sample. If the official archive changes, re-audit before treating output as a reproduction. Neither API snapshots nor private BTC timestamps and forecasts are published. Reserve untouched.
