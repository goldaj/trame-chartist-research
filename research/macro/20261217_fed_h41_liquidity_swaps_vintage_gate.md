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
