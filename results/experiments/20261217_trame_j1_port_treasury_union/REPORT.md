# BTC J+1: two release calendars give disjoint, insufficient coverage

The [frozen protocol](PROTOCOL.md) was committed at `e7e8559056bff7f3c084c7a87e0c247fdf0b8ee6` before calculation. The clock and dates are unchanged from the [Port of Los Angeles](../20261217_trame_j1_port_pulse_capacity/REPORT.md) and [Treasury](../20261217_trame_j1_treasury_pulse_capacity/REPORT.md) one-origin diagnostics.

The same 364 daily 2021 forecast origins contain 178 down and 186 up targets. Both date lists were conservatively timestamped at the following local midnight before alignment to the next UTC origin. We used no release values and fitted no model.

| Fixed mask part | Origins | TWIN errors, down/up |
|---|---:|---:|
| Port only | 11 | 1/1 |
| Treasury only | 12 | 3/3 |
| Both | 0 | 0/0 |
| Union | 23 | 4/4 |

TWIN scores **55.838%** balanced accuracy. Fixing every covered error without introducing any harm would give **58.037%**, an upper bound using known answers, not a forecast. It remains at least **seven additional perfect repairs** away from 60% even with the most favorable target-class mix; eight would suffice regardless of class. The one-origin pair is therefore insufficient as a standalone path to 60% on this panel. This does not evaluate concatenated multiday windows or the predictive value of source data.

Run `python replay.py /path/to/frozen/trame-artifacts`. The script checks the pinned artifact hash and exact cohort. There was no reserve access, parameter optimization or trading.
