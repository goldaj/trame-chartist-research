# Worst-year blending improves training loss, not robust directional accuracy

[Protocol frozen](PROTOCOL.md) at `bdd3667ad702143a68b1a57220bf92ef9b4e00ba`. Fit convex weights on 2017–18; score unchanged 2019 DEV on 8,760 hours and 365 days. Both minimax solutions satisfy the simplex and lower the worse training year's loss versus pooled fitting.

| 2019 DEV | Reference | Uniform | Pooled | Minimax | Minimax lower paired gain vs reference |
|---|---:|---:|---:|---:|---:|
| H+1 | 57.282% | 56.459% | 56.781% | 56.553% | −1.366 pp |
| J+1 | 52.500% | 51.636% | 52.352% | 53.366% | −3.606 pp |

H+1 minimax reduces worst training loss from .689774 to .688944 but loses **0.729 point** vs CUT and causes 470 harms / 406 repairs. J+1 minimax reduces worst training loss from .695041 to .694609, but the optimizer concentrates essentially **all** the blend on the `daily` expert: the +0.865-point DEV estimate is not evidence that an ensemble improves and the lower bound is negative. No promotion or tuning on these dates.

Reproduce with one CPU thread: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py hourly.npz daily.npz`; the [output](output.json) matched across two runs. Source SHA-256 `83ddacedd495a0556cb512d219c9d5f059819a5e0cd6e94f32db2cb490187c04`, output `b81bd964b7bc123615310b079f9a667276c57879b1724167feb3f4f3c891386a`. No 2020/21 MONITOR scoring or 2022–26 reserve data.
