# BTC J+1: signed Lyndon grammar does not transfer

**Decision: do not promote.** The original factorization scores below TWIN, the static movement arm, and shuffled-word control on the aggregate. It loses to TWIN in both years.

| Arm | Balanced accuracy | 2020 | 2021 | Fixes / regressions vs TWIN |
| --- | ---: | ---: | ---: | ---: |
| TWIN | 56.317% | 56.652% | 55.698% | 0 / 0 |
| Count and move | 54.855% | 56.264% | 52.838% | 42 / 55 |
| Original Lyndon order | 51.371% | 50.385% | 52.181% | 86 / 124 |
| Reversed order | 51.068% | 49.674% | 52.222% | 80 / 121 |
| Shuffled order | 53.761% | 55.190% | 51.873% | 57 / 75 |

Original vs TWIN: −4.946 percentage points, paired weekly 95% interval [−8.594, −1.449]. Original vs count and move: −3.484 points [−6.693, −0.234]. The original-minus-shuffle point difference is −2.390 points; no paired significance claim for this comparison. The [hourly test](../20261218_h1_lyndon_grammar/REPORT.md) also lost to its frozen reference. These comparisons do not rule out tokenization approaches using different information.

[Protocol](PROTOCOL.md) frozen at `fd219b9ab1b607ba4100e5ae90b214a6f81ece94`. [Runner](run.py) frozen before the test at `c809a27e0ed3b9201830343335c2bec17a9d768d`; [aggregate output](metrics.json) contains the actual metrics. The repository's [UTC marker](../../../research/trame_parallel/valid_midnight_marker.py) passed on all three synthetic anchors (final marker 7 included; wrong-window marker 100 excluded; rejects gap; ignores future). The market run kept 1,092 TRAIN and 731 MONITOR rows and verified all monitor labels against independent close comparisons. Reproduce from the frozen source archive and daily bank with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <pre-2022 corpus directory> <frozen TWIN bank>`. Reserve untouched, no promotion.
