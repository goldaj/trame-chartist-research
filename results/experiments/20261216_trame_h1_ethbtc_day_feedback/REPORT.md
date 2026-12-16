# ETHDAY-FEEDBACK-H1 — negative exploratory result

Daily ETH/BTC candle shape and turnover did not improve BTC H+1. Updating the residual model as earlier labels arrived made directional performance worse, even though it flipped far more decisions. This is a market-direction test of a particular updater, not a conclusion about all next-token learning or amplitude.

| Variant | Balanced accuracy | 2020 | 2021 | Brier | CUT errors repaired / correct CUT decisions spoiled |
|---|---:|---:|---:|---:|---:|
| CUT | 55.308% | 56.830% | 53.807% | 0.246232 | — |
| BTC only, frozen | 55.244% | 56.786% | 53.725% | 0.246192 | 77 / 88 |
| BTC only, updated | 54.952% | 56.473% | 53.459% | 0.246564 | 589 / 651 |
| ETH/BTC, delayed, updated | 54.474% | 56.045% | 52.935% | 0.247545 | 1182 / 1329 |
| ETH/BTC, fresh, frozen | 55.200% | 56.761% | 53.660% | 0.246192 | 85 / 104 |
| ETH/BTC, fresh, updated | 54.552% | 55.636% | 53.483% | 0.247350 | 1162 / 1295 |

Fresh update versus CUT: −0.756 percentage point, paired block-bootstrap lower 95% bound −1.217 points. It was below BTC-only update by 0.400 point (lower bound −0.786). It beat stale update by only 0.078 point (lower bound −0.307), and was below its fixed fit in both years. The full ETH/BTC update flipped 2,457 decisions and got fewer of them right than wrong. No promotion and no test of different gains.

Trained on 17,087 eligible 2018–19 origins. All 17,520 monitor origins eligible. The fixed CUT array has one 25-hour timestamp jump before 2020 and the replay preserves it rather than inventing rows. Verified 1,461 valid native ETH/BTC daily bars and exact input fingerprints. The extra 24-hour margin is conservative, not exchange receipt-time provenance. The source pair also contains BTC as numeraire; do not treat it as an independent macro instrument. Train/future targets remain unchanged; label updates were delayed until target timestamp was strictly before forecast timestamp. Monitor is historical and not independent confirmation. The 2022–26 reserve was not read.

[Protocol](PROTOCOL.md) frozen in 72f784baaad19c257eb017dc46c785bcf859a328. Run `OPENBLAS_NUM_THREADS=1 python run.py /path/to/authorized/pre-2022-cache` (Python 3.12.16, NumPy 2.3.5, pandas 2.2.3); two byte-identical aggregate replays. [Source](run.py) · [metrics](metrics.json). No raw prices or per-origin decisions shared.