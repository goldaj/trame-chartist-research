# The 2018 three-feature BTC model does not beat TWIN out of time

[Protocol frozen](PROTOCOL.md) at `a643d363bd0f8a2d61f392396f456ae6a435201e`. Reproduced the exact fixed model's 2019 exploratory score **57.870%**. The unchanged 2018 model was then applied to 731 2020/21 historical MONITOR closes. All native Bitstamp labels agree exactly with the existing TWIN trace. No later fitting.

| BTC J+1 | Frozen TWIN | Native static fit in 2018 | Difference | Persistence |
|---|---:|---:|---:|---:|
| 2020 (366 days) | 56.652% | 57.450% | +0.798 pp | 40.451% |
| 2021 (365 days) | 55.698% | 53.332% | −2.366 pp | 44.624% |
| Overall | 56.317% | 54.911% | −1.406 pp | 42.788% |

The positive point estimate for 2020 has a negative paired lower bound (**−3.760 points**). Pooled there are **105 repairs and 124 harms**; paired lower bound **−4.758 points**. The always-down control is 50% balanced. No promotion and no retuning. This independently changes the *dates* from the 2019 comparison, but uses the established historical MONITOR and is not final independent confirmation. The native source check now covers all 731 dates on this BTC J+1 panel, not just 2019.

Reproduce with one CPU thread: `python run.py <btc_2018_19_dir> <eth_2018_19_dir> <frozen_daily_bank.npz> <btc_2020_21_dir>`. The original ETH 2018–19 inputs are checked only to reconstruct the exact parent paired training/DEV cohort. Later native quotes are BTC/USD only. Input digests are in the [matching aggregates](output.json); script SHA-256 `547a994ed2732d389ba4a58912a761d37dfe266c56440b3ac95918434516a163`; output `9433e3d777582475d2da375e0dc4f61dd4d84172db65ccaf1086923d40de4276`. No 2022–26 reserve data or trade.
