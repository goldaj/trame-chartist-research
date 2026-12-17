# BTC: alternate close conventions do not explain most baseline errors

Diagnostics only. All 17,520 H+1 and all 731 J+1 target signs were reconstructed exactly from the canonical minute close, including three H+1 ties treated as nonpositive. We changed the close convention at both ends of a return, without training or scoring a forecasting model on alternative labels.

| Alternate close at each endpoint | H+1 changed | J+1 changed |
|---|---:|---:|
| Penultimate minute close | 1,238 / 17,520 (7.07%) | 13 / 731 (1.78%) |
| Final 3-minute median | 878 / 17,520 (5.01%) | 7 / 731 (0.96%) |
| Final 5-minute median | 1,246 / 17,520 (7.11%) | 7 / 731 (0.96%) |
| Final 15-minute median | 2,395 / 17,520 (13.67%) | 15 / 731 (2.05%) |

H+1 boundary sensitivity is concentrated near zero: under the 5-minute median, 576/1,545 (37.28%) of returns below 5 bp change sign versus 162/11,574 (1.40%) of returns of at least 20 bp. But this convention changes only 355/7,830 (4.53%) of current CUT errors versus 891/9,690 (9.20%) of its correct predictions. Even the 15-minute convention disagrees with only 548 of CUT's errors (7.00%) and with 1,847 correct predictions (19.06%). J+1 has just one disagreement among 320 TWIN errors under the 5-minute convention. The plateau is therefore not explained by this specific kind of label sensitivity; retaining the original target is still the fair comparison. This audit is not a forecast, does not reweight by future return, and provides no irreducible accuracy ceiling.

Protocol frozen at fb5624000aa92d91aa76c189306e7945b090912c. Reproduce with `python run.py <directory-containing-input> <pre-2022-CUT-npz> <pre-2022-TWIN-npz>`. No 2022–2026 data accessed. Raw prices and forecast probabilities are not distributed.
