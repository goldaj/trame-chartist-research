# Fixed NY Fed operation footprints: H+1 insufficient; J+1 not distinctive

[Protocol frozen before label access](PROTOCOL.md) at `0010ab0bfb4382ec3071da6092389d4996126144`. No model was trained. Both MONITOR cohorts are unchanged. The frozen H+1 UTC grid has one existing 24-hour hole in label closes (25 Apr 2020 22:00 through 26 Apr 21:00 inclusive); J+1 grid is complete. There was no clipping of any schedule or placebo footprint.

| Horizon | Baseline full | Eligible origins | Eligible baseline misses | Perfect-edit ceiling (full) | Ceiling: same clock 7 days earlier | Ceiling: 14 days earlier |
|---|---:|---:|---:|---:|---:|---:|
| H+1 | 55.308% | 516 / 17,520 | 245 | 56.704% | 56.719% | 56.670% |
| J+1 | 56.317% | 72 / 731 | 29 | 60.401% | 61.155% | 59.930% |

**H+1:** even fixing every eligible mistake falls short. **J+1:** hitting 60% takes at least 26 of the 29 available repairs with no new errors, even choosing the most valuable repairs first. The same-time placebo a week earlier has more capacity; that is not evidence that the actual calendar identifies unusually repairable cases. The controls overlap with the actual calendar and are descriptive only. The coverage is confined to four audit windows, not the complete Fed calendar.

This is conditional capacity with known future answers, not a directional result or a go-ahead for using archive timestamps as publication times. No auction quantities, public-release assumptions or outcome information beyond the frozen model evaluation labels are used. No reserve access.

Reproduction: `python run.py hourly.npz daily.npz spring20.json autumn20.json spring21.json late21.json`. The [source fixtures](../../../research/macro/20261218_nyfed_treasury_operations_clock.md) are verified by raw file digest; the exact captures are in the audit. Two runs produced byte-identical [aggregates](output.json). Source and output SHA-256: `d02a99ecab9597c77c8252aaa5c7fe2620a8dfbd3e9e00db781a6b6537a39ea2`, `f4a08d33bd5344ac7dec03294db4956250a1e542ee5c2b56226b135a28ed708a`.
