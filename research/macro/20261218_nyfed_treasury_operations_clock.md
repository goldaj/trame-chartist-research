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

## Archive payload follow-up

A direct cloud download of the [official fixed-date JSON](https://markets.newyorkfed.org/api/tsy/all/results/details/search.json?startDate=11%2F15%2F2021&endDate=12%2F13%2F2021&securityType=treasury) succeeded after the browser-only lookup. Raw SHA-256: `bf1b12e2f5fb5a9a018df06dffdf99d78b92047662641a89b2faedbd1ffc69f7`.

- All **20** records have status `Results` and match the PDF as a multiset by operation date, scheduled close and coupon/TIPS family. The detail-row accepted-amount sum matches the official header in **20/20**.
- `lastUpdated` is 46–135 seconds after close (median **80 s**, same local clock assumed within each record). `releaseTime` is 20 or 21 minutes **before** close in every record, so it is incompatible with the documented public *result* clock. Neither API field is verified as first public receipt.
- `lastUpdated` appears at auction-close cadence even though **20/20** records already carry retrospectively populated price statistics. Do not copy the header time to nested prices. The accepted/offered ratio is **27.62–64.32%**, median **37.29%**; it remains a descriptive, not fitted input.

Reproduce the two candidate-clock comparisons with Python 3 and the downloaded JSON:

```python
import json, statistics, sys
from datetime import datetime
rows = json.load(open(sys.argv[1]))["treasury"]["auctions"]
delay, release = [], []
for row in rows:
    def parse(time):
        return datetime.fromisoformat(row["operationDate"] + " " + time)
    close = parse(row["closeTime"])
    delay.append((datetime.fromisoformat(row["lastUpdated"]) - close).total_seconds())
    release.append((parse(row["releaseTime"]) - close).total_seconds())
print(len(rows), min(delay), statistics.median(delay), max(delay), sorted(set(release)))
```

This qualifies an archive payload, **not** a historical intraday receipt. No TRAME score, training, or use of the 2022–2026 reserve.

## Cross-regime falsification: not one clock

The archive supplies three specified comparisons to the late-2021 fixture. All archive records have status `Results`, distinct operation IDs within each window, and reconcile total accepted par to the detail sum.

| Archive window | Operations / dates | `lastUpdated` minus close (min / median / max, seconds) | `America/New_York` offsets, operations |
|---|---:|---:|---|
| [23 Mar–17 Apr 2020][crisis] | 111 / 19 | 95,964 / 1,306,416 / 2,604,664 | 111 at UTC−4 |
| [15 Oct–13 Nov 2020][autumn] | 18 / 18 | 61 / 80 / 169 | 11 at UTC−4; 7 at UTC−5 |
| [12 Mar–13 Apr 2021][spring] | 18 / 18 | 56 / 69.5 / 95 | 17 at UTC−4; 1 at UTC−5 |

In the crisis panel, **49** records share update date April 1 and **62** share May 1. Each of the 111 records carries nested average accepted prices. The grouped dates are consistent with later price enrichment or another bulk archive update, but do not establish which process set the field. The [contemporaneous April 2020 FAQ](https://www.newyorkfed.org/markets/treasury-reinvestments-purchases-faq-200417) separated post-operation public totals from later price publication. Across all **167** records, including the original late-2021 fixture, `releaseTime` precedes close by 20 or 21 minutes, so it remains inadmissible for public result arrival. Treating every local record as EST would shift **139/167** operation closes one hour late under New York timezone conversion.

**Decision:** reject `lastUpdated` as a portable first-publication proxy, even if a one-minute lag looks convincing in a single panel. No intraday auction-result feature or date-safe aggregate is admitted until historical first availability or a defensible dated archival bound is established for each field. No BTC labels, forecasts or reserve were used.

Raw downloaded SHA-256 by linked window:

- Crisis: `6729110898772475cc01321b8e095f7b5da25f77a26574222ee69c4886d130ef`
- Autumn: `11695b2e025135fc7080c2b3250af911ea79d037c5741d7b8d3283bad2c92c29`
- Spring 2021: `96950ef8d21dd1e3fa27b7e5143cc7079edb867a0810071071d63cff1d74c18b`

[crisis]: https://markets.newyorkfed.org/api/tsy/all/results/details/search.json?startDate=03%2F23%2F2020&endDate=04%2F17%2F2020&securityType=treasury
[autumn]: https://markets.newyorkfed.org/api/tsy/all/results/details/search.json?startDate=10%2F15%2F2020&endDate=11%2F13%2F2020&securityType=treasury
[spring]: https://markets.newyorkfed.org/api/tsy/all/results/details/search.json?startDate=03%2F12%2F2021&endDate=04%2F13%2F2021&securityType=treasury
