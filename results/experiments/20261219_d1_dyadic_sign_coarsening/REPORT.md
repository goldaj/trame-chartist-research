# J+1 BTC: dyadic intraday grouping misses the promotion gate

[Protocol frozen](PROTOCOL.md) at `4a4eabe04ca36401c509fd561b3a9cf19fcab450`. 727 dates for fitting (2017–18), all 365 dates of 2019 on identical aligned labels for development. The close-series-derived label agrees on every evaluation date.

| Candidate | 2019 balanced accuracy | Repairs / harms vs TWIN | Paired weekly lower gain vs TWIN |
|---|---:|---:|---:|
| TWIN | 52.500% | 0 / 0 | 0.000 pp |
| Static refit | 52.724% | 89 / 83 | −3.950 pp |
| Coarsening (2, 4, 8 h) | 51.426% | 81 / 81 | −6.504 pp |
| Same-size within-day permutation | 51.061% | 74 / 75 | −5.609 pp |

Real grouping beats the permutation descriptively by **0.365 point** (lower bound **−4.434**), but loses **1.074** points to TWIN and **1.298** to the static fit. An equal number of repairs and harms need not tie under balanced accuracy because class denominators differ. Not promoted. These 2019 figures are not comparable with the 2020/21 benchmarks without rerunning on the same dates; MONITOR was not scored and the 2022–26 reserve remained closed.

Reproduce: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <recovery_root> <daily_bank.npz>`. Two [aggregate outputs](output.json) matched byte for byte. SHA-256 source `6ba49a1762dbb93837da8de9693f597416a401bfa51aebd9af558255b6cbf798`, output `edfefb22af6f4d04a92bda0f13b60a85e65b46502b910793b1bbdc65c318c285`; input hashes are in the output.
