# BTC J+1: use only settled feedback to gate an exploratory specialist

The signed half-hour triplet specialist scored 57.573% versus the 56.317% TWIN reference on the same 731 monitor days, but did not transport from 2020 to 2021. This follow-up tests whether activating it only after favorable past disagreement outcomes helps. Its probability head is fixed after 2019 training. The gate starts empty in 2020 and adds only settled post-training outcomes. A prediction at its origin may use the immediately prior settled label with delay 1; delay 2 adds an extra one-day embargo. No reserve data are read.

A gate favors the specialist on disagreement when the class-weighted cumulative repair-minus-harm is positive across either a 45-calendar-day window or the last eight disagreements, requiring three settled disagreements. The class weights are estimated only in TRAIN. The same procedure is applied to an order-permuted specialist. All values below are balanced accuracy, with 95% paired weekly intervals for change versus TWIN.

| Specialist / gate | Score | Repairs / harms | Interval on lift, pp |
|--|--:|--:|--:|
| Unfiltered ordered | 57.573% | 76 / 66 | -1.895 to +4.207 |
| Ordered, calendar 45, delay 1 | 57.549% | 42 / 32 | -1.073 to +3.532 |
| Ordered, calendar 45, delay 2 | 57.800% | 43 / 31 | -0.832 to +3.747 |
| Ordered, last eight, delay 1 | 56.920% | 37 / 32 | -1.821 to +2.864 |
| Ordered, last eight, delay 2 | 57.322% | 38 / 30 | -1.302 to +3.385 |
| Permuted, calendar 45, delay 2 | 56.979% | 37 / 29 | -1.702 to +2.887 |

The calendar-45 delay-2 result was 60.009% in 2020 but fell to 55.603% in 2021, just below 2021 TWIN (55.698%). In both delays, the apparent pooled gain is compatible with zero. The choice of this specialist was informed by its earlier results on this same monitor; this is exploratory, not independent validation or attainment of 60%. Do not promote the configuration. The result supports testing online feedback on a genuinely preselected candidate and separate, still-blinded data before claiming a durable gain.

Run `python run.py PATH_TO_TRAME_RECOVERY PATH_TO_FROZEN_J1_NPZ`. The inputs are from the fixed pre-2022 bank and the script verifies its logical digest. Only aggregate outputs are published.
