# BTC J+1 path-efficiency contrast: no gain

The frozen [protocol](PROTOCOL.md) was run on its matched historical data. 729 training origins; 364 consecutive monitoring origins, 1 January through 30 December 2021 UTC. All outcome timestamps remained strictly pre-2022. Each column below is balanced accuracy or score difference in percentage points on exactly the same origins.

| Rule | Balanced accuracy | Difference vs TWIN | Repairs / new errors | Paired 95% interval, pp | H1 / H2 difference, pp |
|---|---:|---:|---:|---:|---:|
| TWIN | 55.838% | — | — | — | — |
| Path excess contrast + day sign | 55.642% | -0.196 | 23 / 24 | [-3.119, 2.813] | -1.087 / 0.694 |
| Day sign only | 55.286% | -0.553 | 21 / 24 | [-3.175, 2.397] | -1.026 / -0.150 |
| Same path delayed one day | 55.866% | 0.027 | 21 / 20 | [-3.660, 3.488] | -0.055 / 0.066 |

**Conclusion.** The extra path feature does not beat TWIN, the delayed control, the two-half requirement, or the pre-registered effect-size and interval criteria. Compared with a simple day-sign rule it helps a little on this sample, but that is not an improvement over the live research reference. No new directional model was selected; no reserve data, trade, or PnL. The target stayed next-day direction, not token classification accuracy.

Reproduce from the approved private historical root: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 30 python replay.py PATH`. The [replay](replay.py) needs the pinned daily39 prediction file and three original CSV archives, not data in this repository. SHA-256:
- 2019: `0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c`
- 2020: `cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532`
- 2021: `3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70`

1,000 paired 14-row circular block replicates. There were no missing days between the first and last monitoring origins. Baseline 55.838% is for these matched 364 days, not the global reference score.
