# J+1 BTC: causal next-event threshold chosen by previous token sign

Exploratory completed-day grammar. At the start of the featured day, set the base threshold to three times the previous completed day's median absolute half-hour return (floor 0.00001). Reset accumulated log return at every first exit. After each symbol, fix the two next exit thresholds without future reads: keep both symmetric, lower the threshold in the previous symbol's direction by 25% and raise the opposite by 25%, or invert that tilt. The first symbol always has symmetric thresholds. The final unclosed segment is not assigned an exit. Features shared by all three arms: normalized day net move, average event direction, lag-one direction agreement, duration-weighted signed event tempo, and interaction of tempo with TWIN margin. Also compare with day net alone.

365 TRAIN origins in 2019, 731 fixed 2020–21 historical MONITOR origins. Same TWIN target/origins, fixed L2 0.05 offset and TRAIN-only scaling, same information cut-off one minute before decision time. 1,000 weekly paired draws seed 172039, no later reserve read.

| Arm | Balanced accuracy | Paired interval versus TWIN (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| TWIN | 56.317% | — | — |
| Normalized day net only | 55.986% | [−3.185, +2.281] | 40 / 44 |
| Symmetric exit thresholds | 55.909% | [−3.501, +2.718] | 58 / 63 |
| Bias toward continuation | 54.889% | [−5.178, +2.412] | 100 / 110 |
| Bias toward reversal | 55.869% | [−4.488, +3.287] | 96 / 98 |

Changing the boundary rule causally creates many more decision changes, but neither pivot improved the symmetric control or the locked model. The continuation and reversal effects vary by year with opposite annual patterns; picking the best after looking is not a deployable policy. The experiment does not discard dynamic grammar as a class; it rejects these concrete two sign-conditioned tilts. No candidate retained.

Reproduce with OPENBLAS_NUM_THREADS=1 python run.py <frozen-input-parent> <frozen-daily-bank.npz>. Frozen bank digest checked before use. No market data or score rows distributed.
