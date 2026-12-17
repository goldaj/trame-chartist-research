# BTC H+1: multiscale wavelet contrast is a tie with CUT

The fixed 4/12/20-minute Haar contrast measures whether large intrabar accelerations are biased upward or downward. All 17,520 monitor origins had complete input and were scored with unchanged CUT labels. There were 26,280 usable pre-2020 training hours.

| Residual feature | Balanced accuracy | Paired change (pp), weekly 95% interval | Repairs / harms |
|---|---:|---:|---:|
| Unchanged CUT | 55.308% | reference | 0 / 0 |
| Chronological signed concentration | 55.299% | −0.009 [−0.158, +0.142] | 75 / 77 |
| Absolute concentration | 55.196% | −0.112 [−0.302, +0.078] | 146 / 165 |
| Seven-minute cyclic rotation | 54.972% | −0.336 [−0.563, −0.108] | 158 / 217 |

Actual order does better than the specified rotated control but does not add useful decisions to CUT. Its annual changes are +0.062 and −0.079 points. This warrants no rule change, no selection of scales on these years, and no opening of the 2022–2026 reserve. The result is exploratory.

Protocol frozen at 5b3a7e65ea4a4710c10310f9514377842f75a3cb. Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <directory-containing-input> <pre-2022-CUT-npz>`. All raw inputs and the frozen probabilities remain outside this report.
