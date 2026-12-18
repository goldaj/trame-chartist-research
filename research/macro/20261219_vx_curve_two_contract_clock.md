# CFE volatility term spread: matched futures and settlement clock

Fixed source gate, no BTC labels or fit. The [CFE historical VX archive](https://www.cboe.com/markets/us/futures/market-statistics/historical-data/futures/) supplies expiry-specific settlements; the historical [October 2020 notice](https://cdn.cboe.com/resources/release_notes/2020/Adjustment-of-Daily-Settlement-Time-for-Proprietary-Index-Products-Notice.pdf) moved regular daily VX marking from 15:15 to 15:00 Chicago time effective October 26, 2020. A calculation reference time is not a first market-data publication timestamp; expiry and holidays need separate treatment.

Request only CFE February (G21) and March (H21) standard VX contracts from the issuer's historical archive, not intraday estimates or continuous adjusted roll prices. Fix the fixture to October 19–November 6, 2020. Verify contract identity/source URL, identical trade-day keys and positive distinct settlement values (duplicate/missing dates are reported, not filled). Report which sessions have different nominal UTC clocks and counts before/after change, rule for converting Chicago daylight time, and whether a conservative next UTC day is warranted. No BTC labels, daily expiry value interpolation, any 2022–26 data, or licensing assumptions beyond this source audit. If a link is unavailable, record it; no substitution with present-day series.

## Outcome: source blocked; exchange clock still distinguishes three nominal slots

Protocol commit `b03e148305198d499d78c199e0d469efa249e679`. Both CFE archive-path requests (`CFE_G21_VX.csv`, `CFE_H21_VX.csv`) returned HTTP 403. No input bytes were available; no rerouting, contract-pair comparison, spread values, or BTC score. The HTTP observation does **not** show that the official historical data are missing.

The [issuer's historical notice](https://cdn.cboe.com/resources/release_notes/2020/Adjustment-of-Daily-Settlement-Time-for-Proprietary-Index-Products-Notice.pdf#page=1) specifically includes VX/VXM, uses noon Chicago on early closes, and distinguishes reference time from dissemination after confirmation by the Trade Desk. Nominal normal-session conversion for the 15 weekdays in the fixed comparison:

| Weekdays | Scheduled marking Chicago | Corresponding UTC | Nominal day count |
|---|---:|---:|---:|
| Oct 19–23 | 15:15 CDT | 20:15 | 5 |
| Oct 26–30 | 15:00 CDT | 20:00 | 5 |
| Nov 2–6 | 15:00 CST | 21:00 | 5 |

A commodity token using a fixed 20:00 UTC would thus predate the normal marking for 10/15 scheduled dates in this fixture, before considering confirmation/dissemination or session exceptions. “Next UTC date” adds a buffer but is **not** proof of a historical receipt or a license to splice unverified contract data. No prices or reserve were used.
