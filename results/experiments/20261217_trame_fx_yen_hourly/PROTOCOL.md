# Prior-hour USD/JPY as an independent BTC H+1 covariate

Use the existing normalized HistData USD/JPY bid archive, not the failed
Dukascopy feed. Extract only its H1 gzip member via bounded HTTP ranges from
the authorized GitHub release. Filter to 2017–2021 before calculating prices
for any row. This is a retrospective bar archive with no available_at, so
a one-hour post-close buffer is a research convention, not a proof of
historical delivery. Keep missing or closed-market hours missing; no
forward-fill. Use open-to-close returns rounded to whole bps, clip at
127 bp in absolute value, and do not publish the source series.

Locked 2017–2019 train / 2020–2021 monitor; never load the reserve.
At BTC forecast origin t, use the FX bar that closed at t−1h (opened
at t−2h). Use the same available dates for all variants and the frozen
CUT score margin as offset. Fit one coefficient on a signed FX move,
one on unsigned magnitude as a direction-neutral control, and one on
the return demeaned by UTC weekday/hour means fit on training only
to check calendar dependence. Fixed standardization on train, L2=1.
Report balanced accuracy and paired block-bootstrap 95% interval, numbers
of corrected and harmed decisions, and full-panel effect if inactive dates
keep CUT. Retain only if both monitor years and pooled lower interval
are positive, and signed result beats the unsigned control. No search
over pairs or feature windows using the monitor.
