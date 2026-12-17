# J+1 seasonal ranks within five completed sessions

Split each of five consecutive, fully closed UTC days into eight three-hour blocks. Normalize each day's block returns by its total absolute block variation. Rank each newest block against the corresponding phase on the four earlier days; summarize with an unweighted rank and a rank weighted by newest-day normalized block magnitude. Equal values contribute zero. Compare to the same latest-day normalized net direction and to a control rotating every older day by three blocks. Train the fixed adjustment on 2019 only; evaluate the same 731 origins in 2020–21. The reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| TWIN | 56.317% |
| Latest-day net direction only | 56.997% |
| Aligned phase ranks | 56.470% |
| Rotated phase ranks | 56.118% |

The aligned version corrects 52 TWIN mistakes and spoils 50 initially correct decisions, a +0.153 point change (paired calendar-week bootstrap 95% interval [-2.537,+2.841] pp). The latest-day control beats it in the pooled monitor, but its own gain (+0.680 pp, interval [-1.769,+3.209]) reverses sign between years. No variant is retained. The test addresses fixed three-hour phase ranks, not all seasonal grammars.
