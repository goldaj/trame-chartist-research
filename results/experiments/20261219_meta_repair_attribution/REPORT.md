# Error coverage: a few experts contribute most of the distinct repairs

[Protocol frozen](PROTOCOL.md) at `6ee0544f96fa27216a856884205c4f5e4d246a9a`. **All ceilings use the correct answer** after the fact. The exercise attributes *repair capacity* in the existing bank, not actual predictive skill or deployable scores.

| 2019 DEV | Reference | 2017–18-selected pair | Oracle for that pair | Best 2019 hindsight pair | Full-six oracle | Reference misses uncovered |
|---|---:|---|---:|---:|---:|---:|
| H+1, 8,760 | 57.282% | only_h1 + min15 | 74.579% | 74.579%, same pair | 77.848% | 1,941 / 3,741 (51.9%) |
| J+1, 365 | 52.500% | daily + compass | 67.724% | 68.871%, daily + twin | 70.782% | 107 / 174 (61.5%) |

- At H+1, `only_h1` has fewer raw opportunities (383) than `hour` (702), but contributes **256 exclusive repairs** instead of **6**. The chosen pair shares only **3.24%** of their union, whereas `hour` and `only_shape` share **86.21%**. The 2017–18 pair transports descriptively to this DEV partition. Select diversity by unique contribution, not expert count or raw disagreements alone.
- At J+1 the best complement changes. `daily` provides 26 exclusive repairs and approximately **9.36** out of the **18.28** points of theoretical full-bank gain when splitting shared repairs. Larger banks cannot by themselves fix the separability problem: the oracle is high while the latest causal router is not robust. The next comparison needs to report precision on **actual** changed decisions, not only capacity.
- Every Shapley total is checked exactly against its union with per-class rational denominators. Attribution is not a forecast weight: class truth is explicitly used.

Run `python run.py hourly.npz daily.npz` with the exact archived trace banks. Two byte-identical [outputs](output.json); source SHA-256 `4645e51f6381e6f38e85364499116c9e9bd2780fa6272714ecbefe9968c14665`, output `26871b9893e6f3d4993cc915f79f8230e44c32494df322afd7734fc7eae2844e`. No 2020/21 MONITOR scoring or 2022–26 reserve.
