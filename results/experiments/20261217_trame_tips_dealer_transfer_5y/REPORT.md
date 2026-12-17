# No-refit dealer-rank transfer: original 5-year TIPS

**The result did not transfer.** The ten-year-trained one-field rule scored **33.333%** balanced accuracy on 16 disjoint five-year events, against **54.167%** for TWIN and **50.000%** for the calendar-only majority. This test is from the [frozen protocol](../../../research/macro/20261217_tips_dealer_transfer_5y_protocol.md), not a post-outcome alternative fit.

Same official Treasury query as the original [candidate audit](../../../research/macro/20261217_tips_auction_coverage.md), same raw export fingerprint. Of 34 original 5-year rows, 16 were monitoring events with distinct BTC target dates from all 10-year events. All [22 necessary original result PDFs](verified_result_fingerprints.csv) (monitor events and their trailing references) match CUSIP plus six numerical fields. No overlaps or missing eligible targets. The 10-year model was fitted to the same 30 early 10-year events with identical one-field implementation, then fixed. No five-year labels were used for training or ranking.

| Rule | Event TP / TN (12 up, 4 down) | Balanced accuracy on events | Balanced accuracy on all 1,461 days |
|---|---:|---:|---:|
| Unchanged TWIN | 4 / 3 | 54.167% | 54.014% |
| Calendar-only majority | 12 / 0 | 50.000% | 54.321% |
| Dealer rank transfer | 5 / 1 | 33.333% | 53.936% |

The transfer corrected 4 TWIN decisions and spoiled 5. Pooled event change −20.833 pp; descriptive paired year-block interval [−56.250,+11.667] pp. Only two years had both classes (2019 tie, 2021 −16.667 pp), so annual stability could not be established either. This is a negative portability test on a tiny cohort; it is not an independent time-period test of original 10-year predictability. Neither this test nor the prior 10-year secondary 75% event headline supports a general validated 60% rule. Keep reserve untouched and do not tune on these events.

[Transfer replay](transfer.py) · [PDF reconciliation](qualify.py). Private market inputs are not published; re-create the early comparator using the [same bounded adapter](../20261217_trame_tips_dealer_dispersion/reference_for_event.py).
