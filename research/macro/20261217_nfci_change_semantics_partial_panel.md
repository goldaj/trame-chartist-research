# NFCI: release-to-release change is not the same as the published week-on-week change

Cross-check after the [source gate](20261217_nfci_release_revisions_gate.md). **No market backtest**: the vintage panel stopped at July 2017, before the intended 2020–2021 evaluation.

The [ALFRED release-date export](https://alfred.stlouisfed.org/release/downloaddates?ff=txt&rid=221) was read one vintage at a time for an initial panel from December 2016 through July 6, 2017. Thirty-one date-specific files were verified: 25 Wednesdays, 6 Thursdays. Exact prior-week matching gives 30 adjacent-release pairs. Compare:

1. Current release's last observation minus previous release's last observation.
2. Current release's last observation minus the prior-week observation printed in **the same current vintage**.

The values differ in **25 of the 30** pairs, their sign including zero differs in **13**, and the two changes have strictly opposite signs once. For example, on [February 8, 2017](https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=NFCI&vintage_date=2017-02-08&cosd=2017-01-01&coed=2017-02-08), the comparisons give +0.01 and −0.01 using the previously published [February 1 snapshot](https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=NFCI&vintage_date=2017-02-01&cosd=2017-01-01&coed=2017-02-01). The first definition combines weekly news and the correction to the preceding week's value; the second holds edition fixed.

The retrieval was stopped after an access restriction. No subsequent vintage was inferred from current history, filled from an unofficial mirror, or taken from the closed reserve. The result is a warning to define the feature before scoring, not evidence either change predicts BTC.
