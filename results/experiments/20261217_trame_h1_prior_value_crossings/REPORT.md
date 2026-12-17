# BTC H+1 prior value recrossings: no current-token benefit

The volume-weighted-close proxy and equal-minute mean tokens produced exactly the same decisions as CUT: **53.813%** on 8,759 matched hours, with 8,757 TRAIN hours. The one-hour-lag control scored 53.764% (−0.049 point, 92 repairs, 99 harms), with paired UTC-week interval [−0.330,+0.268] points and opposite signs across the two calendar halves. No promotion or tuning.

There were no gaps among matched monitor origins and 26/27 nonempty UTC week blocks per half. Source and clock semantics: each hour's anchor uses all closes and BTC volumes of the preceding complete UTC hour. It is not trade-level VWAP. [Protocol](PROTOCOL.md) · [Replay](replay.py); use pinned inputs and cache as in the [first-exit diagnostic](../20261217_trame_h1_first_exit/REPORT.md). No reserve access or trading.
