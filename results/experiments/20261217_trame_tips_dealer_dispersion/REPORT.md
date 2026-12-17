# BTC J+1 on 10-year TIPS auction events

**Primary failed.** The single-feature dealer-award rank control is worth one independent preregistered replication, not a validated signal or a full-coverage 60% result.

All 60 pre-2022 candidate auction rows were now reconciled against dated result PDFs (CUSIP and six numeric fields). The [remaining 29 document fingerprints](remaining_result_fingerprints.csv) complement the previously documented 31. No exact historical release time is inferred. The unchanged conservative clock yields 30 TRAIN and 24 MONITOR auction events, with 16 ups and 8 downs in the latter. The 1,461-day full comparison retains TWIN on every non-event origin. Pre-data [model and retention protocol](../../../research/macro/20261217_tips_auction_event_model.md) and [reference bridge](../../../research/macro/20261217_tips_auction_reference_bridge_result.md).

| Rule | Auction-event balanced accuracy | Event repairs / harms vs TWIN | Full 2018–21 balanced accuracy |
|---|---:|---:|---:|
| TWIN | 53.125% | 0 / 0 | 54.014% |
| Calendar-only majority | 50.000% | 13 / 7 | 54.359% |
| **Primary: dealer rank + dispersion** | **53.125%** | **7 / 4** | **54.190%** |
| Stop-out yield alone | 43.750% | 6 / 6 | 53.994% |
| Dealer rank alone | 75.000% | 12 / 3 | 54.588% |
| Dispersion alone | 53.125% | 7 / 5 | 54.131% |
| All three fields | 46.875% | 7 / 6 | 54.059% |

Primary event delta 0.000 pp, annual changes 0.0, +20.0, −25.0, +12.5 pp, year-resampled CI [−15.625,+11.111] pp; fails. The predeclared **secondary** dealer-rank model achieved +21.875 pp event-only and +0.574 pp full-coverage versus TWIN. It improved all four event-year scores (+33.333,+40.0,+12.5,+12.5 pp) and the descriptive paired year-block interval was [+12.5,+33.333] pp. But there were only six auctions each year, four bootstrap clusters, several candidate comparisons, and an extensively reused historical monitor. The dealer rule caught 14/16 ups versus TWIN's 3/16 while its down recall fell to 5/8 from 7/8. Calendar always-up still reaches only 50% event balanced accuracy, so the positive event score is not merely the 16/24 raw majority. Do not select thresholds on this sample.

Next: preregister the exact one-field rule without tuning and qualify an independent cohort, potentially a separate original tenor with unchanged logic and appropriately isolated training/history; don't claim another tenor is a direct replication without testing the transfer. No reserve or trading. The aggregate-only [replay](event.py) uses the dated [public candidate fields](../../../research/macro/data/20261217_tips_auction_candidates_pre2022.csv), [reference adapter](reference_for_event.py) and [PDF reconciliation](reconcile_remaining.py). No raw BTC data, predictions or labels are shared.
