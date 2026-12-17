# BTC H+1: neither genetic nor random search qualifies a switch

[Frozen protocol](PROTOCOL.md). Seven distinct forecast experts, excluding the constant prior control. Each genetic and random optimizer evaluated at most 96 unique genomes per seed, with identical first 12; 16 seeds per optimizer. Every decision is eligible to change independently, but only on the proposed expert's real disagreement with CUT. TRAIN is 2017–2019 and all selection uses its three annual folds. MONITOR is 2020–2021 only.

| Selection | Balanced accuracy on 17,520 monitor origins | Repairs / harms |
|---|---:|---:|
| Unchanged CUT | 55.308% | 0 / 0 |
| Exhaustive zero- or one-condition control | 55.308% | 0 / 0 |
| Random, 16 of 16 selecting unchanged CUT | 55.308% | 0 / 0 |
| Genetic, 16 of 16 selecting unchanged CUT | 55.308% | 0 / 0 |
| Exhaustive TRAIN check over all 721 genomes | 55.308% | 0 / 0 |

621 genomes meet the minimum 24 switches in each training year. The best **penalized** weakest-year improvement among them is −0.0154 pp, below the zero-score stay-put rule. This is a failure of the chosen inputs and grammar to support a stable switch under the frozen criterion, not of genetic search to locate a qualifying rule. Increasing the search budget within this space cannot change the conclusion. It does not establish a general market limit, and the 2022–2026 reserve was not used.

Reproduction: `OPENBLAS_NUM_THREADS=1 python run.py /path/to/forecast-bank.npz`. Two output files compared byte-identical. The runner asserts the exact forecast-bank hash, equal candidate count and equal starting populations. A first dry run stopped at the starting-population assertion before output; the implementation was aligned with the pre-registered same-start rule before reading results. [Runner](run.py) SHA-256 `04d9c3f0b003633b50f9c63d711f8444b14c9e5871f05bb40c802cd12e6b64a4`; [metrics](metrics.json) `28454686e1bbb496a023cf0425d9ce617937d9d24838e465e06cf1eda2e80498`. Only aggregates are published.
