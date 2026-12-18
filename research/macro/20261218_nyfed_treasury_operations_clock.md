# NY Fed Treasury purchases: schedule versus public result clock

## Source gate, not a directional backtest

The [operational archive](https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/treasury-securities/treasury-securities-operational-details) pairs tentative schedules with results exports. The [March 2020 contemporaneous FAQ](https://www.newyorkfed.org/markets/treasury-reinvestments-purchases-faq-200323) distinguishes four availability classes:

| Field | Availability evidence | Qualification |
|---|---|---|
| Planned session, eligible maturities, stated maximum | Advance schedule, subject to change | Preserve the version and prove when that version was public. Do not substitute the final archived schedule for a dated original. |
| Total offered, total accepted, volume by issue | Public site after each operation | Scheduled close is a lower bound, not a receipt. Do not use the immediate dealer result as the public clock. |
| Transaction-price statistics | Separate monthly release in the March 2020 regime; the [February 2022 FAQ](https://www.newyorkfed.org/markets/treasury-reinvestments-purchases-faq.html) describes mid-month publication for the preceding period | Reject operation-time joins; establish the actual release regime on each date. |
| Named counterparties | Roughly two years after the quarter | Not a contemporaneous feature. |

## Fixed source fixture: 15 November to 13 December 2021

The [archived schedule PDF](https://www.newyorkfed.org/medialibrary/media/markets/treasury-securities-schedule-past/HTPC_1115_1213_2021.pdf), both pages, contains **20 planned operations on 17 dates**, including **four TIPS operations**. Fourteen planned closes are 10:30 EST (15:30 UTC) and six at 11:20 EST (16:20 UTC); the three dates with both closes are November 16, November 30 and December 9. December 13 is included because it is the operation date, even though its scheduled settlement was December 14.

For a **schedule-only footprint**, assigning six consecutive hourly origins from the first whole UTC hour after each planned close produces **105 unique hourly origins**: 17 dates × 6, plus three extra origins from the overlapping second slots. It does not show that the result was public at the first hour, that all scheduled auctions occurred as listed, or that a reaction was detectable. The browser lookup did not expose the linked XLSX result files or the sample JSON response; this is a tool observation, not evidence that the publisher rejected the request or lacks the data. Release receipt, revisions, and exact planned-to-realized joins remain unverified.

## Next gate

Before training, obtain and match fixed historical export rows by operation/date and instrument family; check whether any field really represents a first public timestamp against a contemporaneous public artifact. Start with `amount accepted / amount offered` to distinguish take-up from auction size; track TIPS separately and do not call the ratio a surprise without a pre-operation expectation. If only a dated public snapshot is available, retain the date-only path and reject intraday use. Compare against same weekday/time non-event footprints and report unique eligible origins, paired reference errors and a perfect-edit upper bound before a fit. The above fixture was audited without opening the 2022–2026 reserve or market outcomes. No BTC score was generated.
