# Better next-token classification need not give better direction

[Protocol frozen](PROTOCOL.md) at `23a6cf83cea81fe752ad3227e070591be364f14e`. Native Bitstamp sources and identical 1,459 TRAIN / 1,459 DEV aligned rows. The direction bit agrees with the frozen label for every retained row. Context uses delayed tokens only, not the next hour's unfinished data.

| Method | Exact 8-class token correct | Token log loss (lower better) | H+1 direction balanced accuracy |
|---|---:|---:|---:|
| Unconditional token distribution | 24.126% | 1.8784 | 50.000% |
| Latest token | 25.360% | **1.8449** | 49.835% |
| Unordered pair | 26.182% | 1.8530 | 49.583% |
| Ordered pair | **28.376%** | 1.8666 | **50.213%** |
| CUT reference | Not applicable | Not applicable | **58.697%** |

The ordered pair improves exact token accuracy by **4.250 points** versus the unconditional token distribution, but directional balanced accuracy moves only **0.213 point** and remains well below CUT. Even token metrics disagree: one-token context has lower log loss than ordered pair, despite lower top-1 accuracy. The likely informational distinction is that part of what can be learned concerns the other bits (range and close placement); this comparison does not separately identify their contributions. Score future token grammars on **both** structural prediction and target direction instead of treating exact-token accuracy as a proxy for BTC direction. No promotion or tuning on these dates.

Run `python run.py <native_2019_hourly_json_dir> <hourly_bank.npz>`. [Aggregates](output.json) matched across two runs; source SHA-256 `52acc3cfe972f4aefdd64e7998b6d961f753d700e724a32d3c2260408178be09`, output `79c37f8eaead50b71c9371cd1a2fa7ce0976dda0023acbba6273c3c44814cdff`. No 2020/21 MONITOR scoring or 2022–26 reserve data.
