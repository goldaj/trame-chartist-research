# Chicago NFCI: verifies holiday-week fallback without reading modern data

Source-gate follow-up to the [first vintage and clock fixture](20261219_nfci_vintage_clock_fixture.md). The [Chicago Fed historical FAQ](https://www.chicagofed.org/-/media/publications/nfci/nfci-faqs-pdf.pdf#page=3) places regular release at Wednesday 08:30 New York but moves it to Thursday when a federal holiday is on or before Wednesday that week. Prespecify four pairs of ALFRED vintage dates in 2021: Jan 20/21 (observed MLK Monday), Apr 7/8 (ordinary case), Jul 7/8 (Independence Day observed Monday), Nov 24/25 (Thanksgiving on Thursday). For each pair, bound observation dates to the previous 21 calendar days and through the requested vintage date. Record the newest numeric weekly period on each date, whether it advances on Thursday, and whether returned vintage headers correctly tag their requested snapshots. Dates alone cannot prove the hour of public receipt. If a pair cannot be read, report it as unavailable rather than replacing it with a hand-picked week. No BTC labels, forecasts or reserve access.

## Outcome

Protocol commit: `6bc13cf34b84ec171dd0f281ea2fb971ece72eb5`. Eight exact vintage requests succeeded. Each header identified its requested vintage and all returned observation dates respected the pre-2022 bounds.

| Week | Latest reference Friday as of Wednesday | Latest as of Thursday | First appearance within sampled dates |
|---|---|---|---|
| Jan 20/21, holiday Monday | Jan 8 | Jan 15 | Thursday |
| Apr 7/8, ordinary control | Apr 2 | Apr 2 | Wednesday or earlier |
| Jul 7/8, holiday Monday | Jun 25 | Jul 2 | Thursday |
| Nov 24/25, holiday Thursday | Nov 19 | Nov 19 | Wednesday or earlier |

The latest week was **not present on Wednesday in either early-holiday case**. No Thursday advancement is seen in either comparison. A naive Wednesday release assumption would thus give a newer value a full-day head start on both sampled early-holiday weeks. This is an observed difference in ALFRED vintage dates and does not prove a specific intraday receipt time. For a future model, reconstruct holiday-week vintages instead of filling newest values on a generic weekly timer. These four chosen weeks do not establish completeness for any broader panel.

Reproduce from the [ALFRED CSV endpoint](https://alfred.stlouisfed.org/graph/alfredgraph.csv) with `id=NFCI&vintage_date=YYYY-MM-DD&cosd=<date minus 21 calendar days>&coed=YYYY-MM-DD` on all eight dates; enforce the headers and take the latest nonmissing date. No values are redistributed; no BTC prediction or reserve access.
