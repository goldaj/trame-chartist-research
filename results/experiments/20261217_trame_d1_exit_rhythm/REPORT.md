# BTC J+1: variable-duration directional rhythm did not improve TWIN

A day was cut into variable-length segments whenever price moved by a threshold fixed from the preceding full day. The proposed token measured whether the last three exits were more upward or downward than the whole day's exits. All **731** monitor targets had the required minutes, so no difference comes from changing the dates scored. The median full-day word had 59 exits (IQR 42–85 across TRAIN and MONITOR).

| Method added to frozen TWIN | Balanced accuracy | Paired change (pp), 95% weekly interval | Repairs / harms |
|---|---:|---:|---:|
| Unchanged TWIN | 56.317% | reference | 0 / 0 |
| Chronological late-vs-whole rhythm | 54.414% | −1.903 [−3.895, +0.020] | 23 / 36 |
| Chronological whole-day exit balance | 55.039% | −1.278 [−3.270, +0.593] | 23 / 32 |
| Reversed minute-return order | 49.747% | −6.570 [−10.185, −3.155] | 62 / 110 |
| Shuffled minute-return order | 56.041% | −0.276 [−0.711, 0] | 0 / 2 |

The proposed rhythm was negative in both calendar years (−0.645 and −3.063 points). Shuffling changed only two TWIN decisions, so its higher score does not validate random ordering. The chronological model changed more decisions but harmed more than it repaired, and the simpler whole-word balance also failed to improve TWIN. No criterion met, no monitor-selected winner, and the independent 2022–2026 reserve remains closed.

Protocol frozen at f1f41c99ad865bd182ba59fba5067eb0e94dd72c. Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <directory-containing-input> <pre-2022-TWIN-npz>`. 1,095 complete TRAIN targets before 2020, two calendar monitor years, 4,096 paired weekly draws and fixed seed. The source bars and probability bank are not published with this report.
