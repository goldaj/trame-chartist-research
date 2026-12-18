# ETH innovation adds no useful BTC J+1 information here

[Protocol frozen](PROTOCOL.md) at `d598b5a1fd80cf0977f40fcdfb9065270d7a80a0`. 324 train dates in 2018 and 364 origins in 2019 DEV, identical for all arms, one crossing-date excluded. Both native daily feeds match expected calendar grids and all BTC native target labels match those frozen with TWIN. Fit ETH beta from the 30 days **before** the last available move and held the most recently closed day before the origin out of both feature feeds.

| Arm | 2019 DEV balanced accuracy | TWIN repairs / harms | Lower paired gain against TWIN |
|---|---:|---:|---:|
| TWIN | 52.382% | 0 / 0 | 0.000 pp |
| BTC static | 54.050% | 51 / 45 | −2.419 pp |
| ETH residual | 52.261% | 50 / 51 | −4.427 pp |
| Seven-day-stale ETH residual | 52.206% | 59 / 60 | −4.945 pp |

Recent ETH innovation is only **0.054 point** above the stale version, loses to BTC-only features by **1.789 points**, and does not beat TWIN. Static itself has only an uncertain positive point estimate. No quality gain, promotion, or retuning. This asks whether cross-asset information can augment the existing BTC benchmark; it is distinct from taking a BTC model to predict ETH.

Reproduce with one CPU thread: `python run.py <btc_2018_19_dir> <eth_2018_19_dir> <daily_bank.npz>`. [Aggregates](output.json) matched across two runs; source SHA-256 `7a697c4460f1b3261ad850fda5551c6c2df3a7e4f78a27a4dc009b38326bfa36`, output `ed49359ed78d67bfde544a44eebddabe6fbe406446c2cb6213a5905234ffaaa1`. No 2020/21 MONITOR scoring or reserve access.
