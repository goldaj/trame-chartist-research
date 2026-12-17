# TIPS auction pressure: source qualification, not a BTC backtest

A separate candidate from the daily constant-maturity real yield: duration supply and dealer absorption at the original 10-year or its reopenings. Preserve original tenor, actual remaining term, reopening flag and CUSIP; September 2021 was labelled 9 years 10 months but is the **same CUSIP** as July's original 10-year. Likewise, October 21 was a 5-year TIPS issue, not a 10-year observation.

## Reconciled original PDFs

| Auction | Term | Stop (%) | Median (%) | Stop−median (bp) | Published bid-to-cover | Dealer share of competitive awards | Indirect share |
|---|---|---:|---:|---:|---:|---:|---:|
| [2021-07-22 original](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210722_3.pdf) | 10-year | −1.016 | −1.077 | 6.1 | 2.50 | 14.31% | 70.14% |
| [2021-09-23 reopening](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210923_3.pdf) | 9-year 10-month | −0.939 | −1.000 | 6.1 | 2.55 | 12.69% | 71.51% |

Denominator of dealer/indirect shares: total competitive accepted amount. The reopening has nonzero SOMA awards; dividing its grand total tendered by grand total accepted gives ~2.39 instead of the published 2.55. Reconstruct the published figures from the subtotal, not the grand total, and keep public bid-to-cover distinct from competitive allotment. Indirect bidders are not synonymous with foreign investors.

Two papers use definitions that must not be conflated: the [NY Fed market-functioning paper](https://resources.newyorkfed.org/medialibrary/media/research/staff_reports/sr1146.pdf#page=13) uses high minus accepted median; the [NY Fed auction analysis](https://libertystreeteconomics.newyorkfed.org/2015/01/frn_follow-up_who_are_the_market_participants/) describes the gap versus the when-issued market at auction close. Only the former is recoverable from these PDFs. It is bid dispersion, not a market surprise. Do not substitute either for a daily 10-year real yield.

The [July offering announcement](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/A_20210715_3.pdf) and [September reopening announcement](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/A_20210916_1.pdf) both give 13:00 New York (17:00 UTC then) as the competitive close. That is not observed receipt of the actual result. The results are date-stamped, without an exact release time identified here. Japanese/European holidays and a fixed UTC hour do not determine U.S. auction publication. No same-hour eligible origins, and a conservative daily prototype may use only the first UTC daily origin after the entire New York result date has elapsed. Market surprise remains unqualified without a contemporaneous, comparable when-issued quote.

## Next gate

Use the [Treasury archive](https://www.treasurydirect.gov/auctions/announcements-data-results/announcement-results-press-releases/auction-results/) and [Fiscal Data dictionary](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/) to count eligible auctions and check original PDFs against exported figures, keeping 5/10/30 years and new versus reopened separate. Freeze the population and minimum sample size before touching labels. Compare publication-day calendar alone, sign of real-yield level/change, and dealer/dispersion additions on the **same** event cohort. A release-only event test is not a full daily forecast; report full-coverage effect separately without oversampling auction days. Two input examples, no score or reserve read.
