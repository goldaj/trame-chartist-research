# CFTC positioning: two holiday overrides and a revision witness

The CFTC [special announcements archive](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) resolves two within-monitor exceptions to the nominal Friday clock. The following archive report dates are observations, not availability:

| As-of | Regular Friday assumption | Publisher evidence | CFTC standard Bitcoin contract |
| --- | --- | --- | --- |
| 2020-12-21 (Monday) | 2020-12-25 | CFTC retrospectively confirms publication on 2020-12-28 (date only) | [TFF futures-only archive](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2020/futures/financial_lf122120.htm), code 133741; 12,603 OI |
| 2021-06-15 (Tuesday) | 2021-06-18 | Juneteenth exception announced for 2021-06-21; evidence is a scheduled date, not receipt | [TFF futures-only archive](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/financial_lf061521.htm), code 133741; 7,528 OI |

The Friday join would make both snapshots available three calendar days early. For a retrospective sensitivity rule, when evidence is a confirmed release date but no timestamp, use the next UTC midnight after the entire local release date has elapsed (the Dec 28, 2020 row can enter at 2020-12-29 05:00 UTC, or the next daily UTC origin). Mask the June scheduled-only fixture until actual publication is confirmed. Do not equate file presence with receipt. These two examples do not certify weeks in between, and an exact timezone conversion does not resolve an unknown source clock.

There is also a separate revision risk for world-token inputs: the archive says an Apr 3, 2019 reporting-firm correction added positions to Mar 26 as-of figures initially published Mar 29, including 10-year Treasury notes (043602), VIX futures (1170E1), E-mini S&P (13874A), Nasdaq-100 (209742), and COMEX gold (088691). Bitcoin 133741 is not among the instruments named in that notice. Merely adding a normal publication lag would not undo such a revision. Exclude affected amended values unless the first print is preserved, and treat an annotation as evidence for the named instruments only.

Two source fixtures only. No predictive fit, no market labels, and no use of the 2022–26 reserve.
