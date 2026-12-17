# A prior-hour yen quote did not improve BTC H+1

On the exact same 10,508 available FX monitor origins, CUT scored **55.024%**
balanced accuracy; the signed USD/JPY correction scored **55.008%**. It
changed 36 decisions, repairing 17 and harming 19. Its pooled paired
95% interval was [−0.122, +0.086] percentage point. The year effects
differed: +0.074 point in 2020, −0.121 in 2021. Demeaning by training
weekday/hour did not change the conclusion (11 flips, −0.009 point).
The unsigned magnitude control made 129 changes and lost 0.168 point.
Keeping CUT on inactive origins gives 55.298% on all 17,520 monitor origins
vs 55.308% for CUT. No directional signal is retained.

The input comes from the user's checksum-locked HistData release. Only its
2.01 MB compressed H1 member was read, with bounded byte ranges. 27,557 of
43,824 pre-2022 hours had complete source records; the 2017–2019 common
training set had 17,049 origins. Independent USD/JPY bid bars are not
publish-time receipts: the one-hour post-close buffer is explicit, more
conservative than zero-lag but not a certified original vintage. Missing
hours weren't carried forward. The archive is not mirrored here.

To reproduce, use the authorized release's normalized
HISTDATA_USDJPY_BID_QUOTE_H1.csv.gz as input to `encode.py` and pass the
result plus the frozen hourly BTC bank to `audit.py`. The two input
payloads are hash checked. The pre-2022 forex data was obtained from the
existing archive; the unavailable Dukascopy path wasn't needed. The
2022–2026 BTC reserve remained closed.
