# How much a good month can flatter the original references

[Protocol frozen](PROTOCOL.md) at `ceddd1a16547b50446ac7b1a0fab4b219e8fb70e`. Sixty fixed UTC calendar months (2017–21) per horizon; no model refit, no decisions changed and no reserve. The exact frozen baselines occasionally reach 60% on a calendar month even without a new grammar.

| Reference | Pooled 2017–19 | Pooled 2020/21 | Months ≥60%, 2017–21 | Months ≥60%, 2020/21 | Earlier high followed by another high |
|---|---:|---:|---:|---:|---:|
| H+1 CUT | 55.985% | 55.308% | 3 / 60 | 0 / 24 | 0 / 3 |
| J+1 TWIN | 53.283% | 56.317% | 16 / 60 | 7 / 24 | 2 / 16 |

CUT's monthly maximum is **62.062%** in 2019. TWIN reaches **70.714%** during one individually small 2020 month, although its pooled score stays at 56.317%. This isn't a negative significance test or an argument to skip live months: the periods overlap with prior development and the monthly transitions are temporal observations, not independent samples. It is a useful scale for interpreting a candidate that crosses 60% once. Compare to the same frozen reference on exactly the same origins and ask for transport before discussing a real improvement.

[Aggregates and monthly confusion matrices](output.json); two byte-identical reproductions with `python run.py hourly.npz daily.npz` and strict input digests. Source SHA-256 `07dc7b22079964718f3d78369cadda728e715820091dca584c3f39f5a88d0bff`; output `834549566e867c0e6372556f3c0521ee487199335816c7bb0c74a49e2ef85193`.
