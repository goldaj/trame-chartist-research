# H+1 BTC: protected mixtures with fixed or post-close Brier weights

Eight frozen price/shape specialists: CUT, hour, whole, 1-minute, 5-minute, shape-only, H1-only and 15-minute; exclude the prior-only/constant directions so a mixture is not an oracle artifact. Every mixture protects the reference with 50% fixed CUT probability. Allocate the other half either uniformly, according to exponential negative Brier loss on TRAIN only, or by a seven-day decaying Brier state. The loss-to-weight multiplier is fixed at 60 for the two weighted arms, no tuning. Score on common dynamic threshold, the same class prior used by CUT. Online loss is incorporated only when its target close is strictly before the next decision cutoff, never after or at that boundary.

8760 TRAIN 2019, 17,520 2020–21 historical MONITOR. Same hourly origins/target. 1,000 paired daily block repeats seed 172050. This tests a fixed decoder/combination, not every possible ensemble. No market data or frozen predictions distributed and no use of 2022–2026.

| Arm | Balanced accuracy | Paired interval versus CUT (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| CUT | 55.308% | — | — |
| Equal protected mixture | 55.014% | [−0.599, +0.014] | 356 / 408 |
| Frozen TRAIN Brier mix | 55.117% | [−0.488, +0.114] | 333 / 367 |
| Post-close Brier mix | 55.100% | [−0.511, +0.091] | 349 / 386 |

Both weighted arms improve on the equal mixture by a small amount but none improves on CUT, and both calendar years are negative versus CUT in all three cases. Adaptation is slightly worse than freezing the Brier combination. No candidate retained; accountability hinges on creating new interventions, not only reweighting correlated specialists.

Re-run with OPENBLAS_NUM_THREADS=1 python run.py <unused-frozen-root> <frozen-hourly-bank.npz>; input bank digest is asserted.
