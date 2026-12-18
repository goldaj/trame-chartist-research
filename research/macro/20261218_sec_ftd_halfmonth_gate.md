# SEC settlement fails: outstanding balance, not a contemporaneous flow

**Status: source gate only; not admitted to the BTC backtest.** The [SEC official file guide](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data) distinguishes settlement date from publication. These files carry the aggregate NSCC outstanding share balance, not the number of new fails, not their age, and not a direct measure of short selling. The optional price is the preceding close, not the release price. Use identifier plus dated security metadata, not ticker strings alone.

Using the archive labels for November–December 2021 and the SEC's general schedule (not verified historic timestamps):

| Settlement period | Nominal window | Implication for the pre-2022 gate |
| --- | --- | --- |
| 2021 November first half | End of November | Only eligible after contemporaneous version/receipt is confirmed |
| 2021 November second half | Around December 15 | Same requirement |
| 2021 December first half | End of December | Boundary case: no proved receipt that admits an H+1 or J+1 origin |
| 2021 December second half | Around January 15, 2022 | Excluded, even though its settlement dates are in 2021 |

This is a release convention, not a promised date; SEC documentation explicitly disclaims a guaranteed posting date. The archive index was read for labels only; ZIP contents and market observations were not accessed. Never forward-fill a new batch backward to its settlement dates.

Two independent availability tests are needed for any future experiment. First, require a timestamped first-seen copy or an equivalent contemporary receipt for the exact packet, plus explicit coverage of the settlement-date row. On covered post-2008 files a missing record can be consistent with zero outstanding, but an absent or unreceived file is never a zero. Second, read balances as balances: a synthetic series moving from 100 to 120 can reflect 20 new fails and no clears, or 120 new and 100 clears. Both have a measured net change of 20 shares; neither identifies gross activity.

The plausible feature is a cross-ETF balance-pressure measure lagged to confirmed receipt, e.g. outstanding shares divided by shares outstanding known at that moment. Compare ETF groups and a packet-arrival-only placebo on equal origins, control stale-versus-fresh versions, and resample by release events rather than treating many repeated hourly values as independent. Do not mix it with FINRA short-sale volume. No BTC labels, forecasts, or reserve data were used.
