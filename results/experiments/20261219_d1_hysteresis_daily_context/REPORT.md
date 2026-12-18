# Daily causal hysteresis does not improve the J+1 reference

[Protocol frozen](PROTOCOL.md) at `03e6c528df42a9b0abf7816380af22dc5267da87`. 700 TRAIN origins from 2017–18 and all 365 DEV origins in 2019, exact native labels matched. Actual/stale token branches use only moves before the decision origin, with one full-day embargo. Adaptive segmentation yields **4.76** closed tokens per 20-day window on average, versus **4** for fixed width.

| Arm | Balanced accuracy, DEV 2019 | Repairs / harms vs TWIN | Paired lower gain vs TWIN |
|---|---:|---:|---:|
| TWIN | 52.500% | 0 / 0 | 0.000 pp |
| Static base | 52.807% | 87 / 81 | −4.154 pp |
| Adaptive | 50.529% | 73 / 76 | −6.312 pp |
| Fixed width | 51.943% | 86 / 83 | −4.309 pp |
| Adaptive, stale by seven days | 50.745% | 76 / 78 | −6.152 pp |

Adaptive loses **1.414 points** to fixed width and **1.971** to TWIN, despite changing decomposition. No promotion or tuning on these dates. Paired [H+1 market fixture](../20261219_h1_hysteresis_matched_market/REPORT.md) was also unfavorable but covers a different horizon and cohort; no pooled significance is implied. No 2020/21 MONITOR scoring or 2022–26 reserve.

Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <native_daily_json_dir> <daily_bank.npz>`. [Aggregates](output.json) matched across two runs. Source SHA-256 `c70e00fa942225137a50332d4eae045535f082a8c3d35e1b2993c9489d5741c3`, output `7975f29a5c05105484de177710b06c760bb683a5b973066c12ef59d7a980d8cf`.
