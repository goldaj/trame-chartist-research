# Bitstamp minute bars: a flat minute is not the same as a zero-volume minute

The archived one-minute files have complete UTC minute grids in 2019, 2020 and 2021. Every recorded zero-volume minute in this check has identical open, high, low and close, and repeats the preceding contiguous close. However, many positive-volume minutes also have identical open/high/low/close. This verifies the representation, not whether the exchange had a trade or an upstream data interruption on a specific timestamp.

| Year | Minute rows | Volume zero | Zero but non-flat | Positive volume yet flat | Hours with a zero minute | Entire zero-volume hours |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | 525600 | 17261 (3.28%) | 0 | 45078 | 4063 | 0 |
| 2020 | 527040 | 8146 (1.55%) | 0 | 25586 | 2555 | 4 |
| 2021 | 525600 | 3662 (0.70%) | 0 | 11302 | 1724 | 0 |

Zero-volume prevalence falls by roughly 4.7× from 2019 to 2021, crossing the training/monitor divide. A token using inactivity can thus encode source or time regime as well as chart mechanics. Future experiments should separate zero recorded volume from zero return, verify refresh behaviour, keep fixed membership for direct comparisons, and compare with a source/time-matched witness. An all-zero hour is a quality flag, not proof of no trading. These are full annual raw grid counts, not counts on CUT's exact 17,520 forecast lock. No forecast models, labels, or 2022–26 reserve were read. Run `python run.py PATH_TO_LOCKED_MINUTE_FILES`.
