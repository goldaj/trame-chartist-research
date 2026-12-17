# Backward BTC comparator bridge passed, before event scoring

[Predeclared procedure](20261217_tips_auction_reference_bridge.md) · [Replay](tips_reference_bridge.py). The hourly source was streamed using the already-frozen pre-2022 record count (87,672) in H1 metadata, not read to end or hashed in full. An iterator hard-stopped at that count, independent of price values; every yielded timestamp was checked strictly before 2022 and the last was 2021-12-31 23:00 UTC. No post-cutoff row was yielded or used. The digest of admitted timestamp/close/volume arrays was `a458734bdf108dac7d9a3c7524f62bf225893421dbc3d46beb54a35b597d53cd`.

Only the fit schedule was extended. Original encoder source fingerprint matched; the same expanding ridge, priors and 20-day embargo were applied. Existing 2017–21 exact overlap: **1,826 dates; max probability difference 0, max prior difference 0, no directional mismatch**.

| Added score year | Eligible fit rows | Baseline predictions |
|---|---:|---:|
| 2013 | 324 | 365 |
| 2014 | 689 | 365 |
| 2015 | 1,054 | 365 |
| 2016 | 1,419 | 366 |

The four fits meet the 250-row and two-class prerequisites. Exact candidate timestamp overlap after the predeclared New York date delay is 30 TRAIN and 24 MONITOR events, excluding the six 2012 dates with no comparator. This is potential coverage before checking every PDF and label support. The event targets were not queried or scored, and market rows, predictions and labels are not included in this report. Only after completing vintage verification can we check each class count and decide whether the frozen event screen can run.
