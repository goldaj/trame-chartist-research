# GEN-SEG-0 — genetic segmentation, synthetic controls only

Pre-registered [protocol](PROTOCOL.md), commit 2f39b527fc745fbf48171232d7673241ec42ced6. Search mutated the segmentation rule (metric, threshold, max duration and context-dependent barrier) and decoder, not a router between models. Each search strategy used the same first 12 candidates and 72 unique TRAIN evaluations per optimizer seed. 16 optimizer seeds per dataset; 384 train / 1,536 monitor paths for each independent dataset, no financial data. Selected by TRAIN balanced accuracy only.

| Synthetic dataset seed | Fixed 8-step | Planted grammar | Random, median | Genetic, median | GA minus random |
|---|---:|---:|---:|---:|---:|
| 20261216 | 53.88% | 74.21% | 56.26% | 56.98% | +0.72 pp |
| 20261217 | 55.40% | 74.26% | 58.22% | 59.78% | +1.56 pp |

Neither method recovered the planted genome or its exact TRAIN plus MONITOR decisions on any of the 16 seeds per dataset. Genetic produced 14 and 15 distinct stable winning genomes; random 15 and 16. Best (not selection criterion on monitor) genetic was comparable on the first dataset and worse on the second. Independent no-signal median results were 50.23/49.78% genetic vs 49.69/49.66% random. With reversal only after training, genetic fell to 43.02/40.22%; complementing the monitor labels exactly reverses balanced accuracy, so this measures regime mismatch and not a second independent performance test.

**Decision:** the frozen +1 pp criterion on both stable datasets is not met. No BTC promotion or larger run justified by this pilot alone. At this budget a direct genetic search can help on an individual planted regime, but it did not reliably recover or even approximate the planted rule's performance; the comparison is synthetic and sample-dependent, not a verdict on all genetic algorithms. A future design needs a domain-justified inductive bias (e.g. minimum support for each boundary type); replay existing tests rather than tuning to this synthetic monitor. Two byte-identical [aggregate runs](metrics.json), [source](run.py), Python 3.12.16 and NumPy 2.3.5. Run `OPENBLAS_NUM_THREADS=1 python run.py`. No 2022–26 reserve or market access. 