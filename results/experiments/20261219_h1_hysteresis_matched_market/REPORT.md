# H+1 adaptive hysteresis tokens change segmentation, not in the useful direction

[Protocol frozen](PROTOCOL.md) at `3059d26a053e9cdb5d07d411f4e9709314ba00e4`. 539 fit origins in November 2019; same 741 December DEV decision origins and original labels as the [delayed venue pilot](../20261219_h1_binance_lagged_venue/REPORT.md). The adaptive representation produces **14.14** closed tokens per complete hour on average versus **12** for fixed width, so it actually changes the decomposition.

| Variant | Balanced accuracy, DEV Dec 2019 | Repairs / harms vs CUT | 5th percentile gain vs CUT |
|---|---:|---:|---:|
| CUT | 60.861% | 0 / 0 | 0.000 pp |
| Base only | 59.261% | 72 / 84 | −4.642 pp |
| Adaptive hysteresis | 55.481% | 69 / 109 | −8.050 pp |
| Fixed five-minute grammar | 58.047% | 72 / 93 | −5.772 pp |
| Adaptive geometry one week stale | 56.294% | 85 / 119 | −8.247 pp |

The adaptive candidate loses **2.565 points** even to the fixed same-shaped grammar and **0.813** to its stale witness. The finite causality fixture guards token construction; it does not lift forecast quality. No promotion or tuning on December. The 60.861% CUT is the existing reference on a small development month, not independent confirmation. No 2020/21 MONITOR scoring or 2022–26 reserve.

Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive_dir> <hourly_bank.npz>`. [Aggregates](output.json) matched across two runs. Source SHA-256 `bb83af7a27bf6883301e8a07bc8de265862ad5e2118da93ba72148f692367a7b`, output `6ca502ea5fb3785beb7cf523d8cac6cacd84c148ddd27e4d8aed126dd1a0394d`. Input hashes are in the output.
