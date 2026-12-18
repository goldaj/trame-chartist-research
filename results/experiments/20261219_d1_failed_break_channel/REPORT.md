# J+1 BTC failed breakout: exact labels, no improvement over TWIN

[Protocol frozen](PROTOCOL.md) at `4ecf81c80234b057686ead6553504f4e67d02814`. All 718 fitted and 365 scored eligible daily labels agree exactly with the direction between consecutive native Bitstamp closes. All input years have a complete UTC daily grid. In 2019 DEV the two separate failed-break flags trigger on 56 lower and 49 upper excursions; these are counts of flags and can overlap.

| 2019 DEV candidate | Balanced accuracy | Reference repairs / harms | Lower paired gain against TWIN |
|---|---:|---:|---:|
| TWIN | 52.500% | 0 / 0 | 0.000 pp |
| Static refit | 50.415% | 97 / 99 | −6.657 pp |
| Failed breakout | 50.762% | 86 / 88 | −6.207 pp |
| Same token seven days stale | 51.609% | 87 / 86 | −5.479 pp |

The event representation beats the static model descriptively by **0.347 point**, but loses **0.847 points** to the stale control and **1.738 points** to TWIN. No promotion. The source recovery does make native daily prices usable for exact labeling on this particular pre-2020 cohort. It does not certify publication receipts or that later years match.

Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <native_daily_json_dir> <daily_bank.npz>`. [Aggregates](output.json) matched across two runs. Source SHA-256 `4aa5c3d2d0044ee06abd5657d6532d491d183a891e95d780a95ac86118896616`; output `a014a6fb8a7dc64ffdef361499efd1812eec770904a095b39fb7508037e21b76`. No 2020/21 MONITOR scoring or 2022–26 reserve data.
