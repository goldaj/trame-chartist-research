# Small monitor gains can appear after repeating a label-blind rule

On the frozen 2020–21 BTC windows, 1,000 families of 64 random rules flip only existing baseline/expert disagreements. Rules draw independently within month and baseline-direction strata, taking floor(10% of each stratum's eligible rows). Only the retrospective ranking uses the true directions. A positive maximum is **not** a predictive result.

| Horizon | Flips per rule | Mean single-rule delta | Median best of 8 | Median best of 64 | Best of 64 ≥+0.25 pp |
|---|---:|---:|---:|---:|---:|
| H+1, 17,520 hours | 499 | −0.181 pp | −0.005 pp | +0.109 pp | 1.8% |
| J+1, 731 days | 3 | −0.059 pp | +0.126 pp | +0.401 pp | 98.3% |

At H+1 only 1.8% of best-of-64 families hit +0.25 pp; the middle 95% of hindsight maxima is about +0.018 to +0.246 pp. At J+1 only three of 48 strata had enough eligible days for even one flip after flooring. The large frequency for +0.25 pp is therefore a **three-decision selection effect**, not evidence that the whole daily research is explained by this null, or that performance at equal intervention rate transfers from H+1. None of the simulated families hit +0.50 or +1.00 pp. For follow-up, predefine a daily null that matches the actual number and distribution of switches; do not lower or round up the budget after seeing this audit.

The simulation uses the exact hypergeometric distribution of the number of rescued errors under label-blind sampling without replacement inside each stratum, then weights successes and errors by the class denominators for balanced accuracy. It does not choose historical failures. Real grammar trials can be correlated and can use entirely different budgets; 64 is a diagnostic grid point, not an estimate of the project's effective number of trials. No new forecast, reserve evaluation, trading or PnL.

[Preregistration](PREREG.md) · [Code](pilot.py) · [Metrics](metrics.json).
