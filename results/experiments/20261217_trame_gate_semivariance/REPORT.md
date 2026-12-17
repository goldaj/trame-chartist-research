# Signed semivariance acceleration did not improve BTC H+1

This is the exploratory test in PROTOCOL.md, using 17,520 identical monitor
origins, 2017–2019 for training and 2020–2021 for monitoring. Direction is
always the next completed hourly bar; inputs use only the last closed hour.
The baseline is CUT at 55.308% balanced accuracy. The 2022–2026 reserve
was not read. No variant was tuned on the monitor.

| Correction | Flips (repairs/harms) | Balanced accuracy | Paired lift, 95% weekly-block interval |
|---|---:|---:|---:|
| Half-order acceleration everywhere | 460 (205/255) | 55.023% | −0.285 pp [−0.528, −0.029] |
| Half-order acceleration, only in risk gate | 68 (35/33) | 55.319% | +0.011 pp [−0.078, +0.093] |
| Order-free signed semivariance everywhere | 687 (280/407) | 54.594% | −0.714 pp [−1.016, −0.413] |
| Order-free signed semivariance, only in risk gate | 21 (12/9) | 55.325% | +0.017 pp [−0.041, +0.076] |

Neither gated variant gained in both years. The simpler order-free control
has the larger, still inconclusive, gated lift. The time-order feature is
not retained as a directional correction. This does not invalidate the
separate ability of the gate to predict movement size. Do not select among
these variants based on this panel; prefer candidate measurements not
already encoded by the BTC bars.

Reproduce with `OPENBLAS_NUM_THREADS=1 python run.py PATH_TO_FORECAST_RECOVERY`.
The exact pre-2022 forecast bank is hash-locked as in the movement-size work.
Only aggregate results are published.
