# TRAME source gate — Fed central-bank USD liquidity swaps (H.4.1)

**Status:** source audit only, not a directional BTC backtest. The 2022–2026 reserve was not read. This indicator is a stock of outstanding swap usage, not a policy announcement, authorized limit, or general measure of global dollar liquidity.

| Wednesday observation | Thursday release date | Wednesday stock (USD millions) | Average of daily figures (USD millions) |
|---|---|---:|---:|
| 2020-03-18 | [March 19](https://www.federalreserve.gov/releases/h41/20200319/h41.htm) | 45 | 45 |
| 2020-03-25 | [March 26](https://www.federalreserve.gov/releases/h41/20200326/h41.htm) | 206,051 | 168,814 |
| 2020-04-01 | [April 2](https://www.federalreserve.gov/releases/h41/20200402/) | 348,544 | 327,787 |

Read table 1 and use the Wednesday column for the stock; do not silently substitute the first (weekly-average) column. The third nominal stock is +142,493 million over the second, whereas the weekly-average change is +158,973 million. The [Fed's release description](https://www.federalreserve.gov/RELEASES/h41/about.htm) says publication typically occurs around 16:30 on Thursday. Use the date on each archived release rather than synthesizing Thursday publication around holidays. Archive pages certify the vintage and date; the standard clock is nominal, not a historical observation of the exact posting second.

In these three U.S. daylight-time weeks, binding the Wednesday observation at next midnight UTC would admit it about 20.5 hours too early relative to the nominal Thursday clock. A causal H+1 loader should conservatively wait for validated publication and skip same-hour trading on approximate clocks; a first J+1 screen can make each release available at the UTC midnight strictly after its dated release, with no Thursday-midnight values. March 19's [separate 09:00 EDT announcement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200319b.htm) concerns newly authorized lines, not the Wednesday balance or subsequent utilization. Do not mix the event timestamp with the stock timestamp.

Next gate: freeze a broader 2018–2021 archive manifest with real release dates, null/definition checkpoints and sufficient pre-2020 nonzero variation before any J+1 fit. Use signed asinh change rather than dividing by a near-zero previous stock; match origins, compare to TWIN, test a fixed +1-day release delay, and leave the March–April COVID episode out as a regime stress test. Avoid claiming signal from three deliberately stressed dates.

## Thanksgiving stress test: never trust the URL date

| Wednesday observation | Official printed release | URL date | Wednesday stock, USDm | Week average, USDm |
|---|---|---|---:|---:|
| 2018-11-21 | [Friday Nov 23](https://www.federalreserve.gov/releases/h41/20181123/h41.htm) | Nov 23 | 58 | 58 |
| 2019-11-27 | [Friday Nov 29](https://www.federalreserve.gov/Releases/h41/20191128/h41.htm) | **Nov 28** | 47 | 47 |
| 2020-11-25 | [Friday Nov 27](https://www.federalreserve.gov/releases/h41/20201127/) | Nov 27 | 7,845 | 7,673 |
| 2021-11-24 | [Friday Nov 26, 16:30 ET](https://www.federalreserve.gov/releases/h41/20211126/) | Nov 26 | 268 | 268 |

The Thursday 16:30 rule is early on all four. More subtly, the 2019 archive slug shows Thursday even though the body/title explicitly say Friday. For date-only field admission, pick the UTC midnight strictly after the printed Friday release: a synthetic Thursday process would introduce one extra early J+1 origin. The 2021 page states an explicit 16:30 Eastern release marker (21:30 UTC); the other rows in this small table are used as dates, not exact posting-time evidence.

A bounded direct-reader smoke test against six candidate archive slugs from the cloud returned three timeouts and three 403 responses; those attempts were not treated as missing releases or worked around. The above rows were read independently through the official Fed pages available to web search. HTML variants include both preformatted and structured tables, so a bulk loader still needs versioned fixtures and a cross-format numeric agreement test. No backtest score yet.
