# Weekend calibration damages, rather than improves, J+1 on 2019 DEV

[Protocol frozen](PROTOCOL.md) at `57f2d44d671e3e78d3a41ee56291b993c79daa94`. Train 730 frozen-label dates from 2017–18; score all 365 in 2019, including 104 Saturday/Sunday UTC decision origins and 261 others. The shifted control puts the same binary flag on Monday and Tuesday.

| Arm | Full DEV BA | Weekend | Weekdays | Lower paired gain versus TWIN |
|---|---:|---:|---:|---:|
| TWIN | 52.500% | 57.684% | 51.348% | 0.000 pp |
| Global calibration | 50.897% | 52.624% | 50.379% | −5.727 pp |
| Weekend-specific | 50.545% | 50.000% | 49.903% | −6.130 pp |
| Shift +2 days | 50.947% | 51.124% | 51.142% | −5.790 pp |

The unmodified reference appears better on weekends, but a separate learned weekend calibration does not capitalize on that: 67 repairs and 70 harms, pooled **1.955 points below TWIN** and below the calendar placebo. A subgroup difference does not establish a stable interaction. No promotion or tuning and no exception to the requirement to predict on all dates.

Reproduce with one CPU thread: `python run.py <daily_bank.npz>`; [aggregates](output.json) matched across two runs. Source SHA-256 `0e7d5443d7df079eb59f946fe9823ef7a7b7fdcdbb18ddf4b0d8476199bbf04c`; output `79bb138d584abec51f6b41e2d19f6e52f307eef83f7e62515be77f0f96b44d1f`. No 2020/21 MONITOR scoring or 2022–26 reserve data.
