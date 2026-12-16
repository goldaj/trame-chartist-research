# Mempool fee pressure, pre-2022: source qualification only

**16 December 2026 UTC.** Candidate independent input for BTC TRAME, not a price backtest. The reserve remains closed. No wallet or transaction identifiers are needed.

## A historical source with actual observations

Lehar and Parlour, [Miner Collusion and the Bitcoin Protocol, appendix D.1–D.2](https://www.tse-fr.eu/sites/default/files/TSE/documents/conf/2024/digital_currency/paper_lehar.pdf#page=45), report using Jochen Hoenicke minute snapshots from 16 December 2016, with 46 fee buckets. In their sample, 7,914 gaps exceeded 70 seconds, up to 35 hours. This is evidence that observations existed, not proof that an equivalent minute archive is currently downloadable. Their separate detailed sample in this version ran from 7 March 2020 through 9 November 2021 but retained transactions eventually mined. It cannot be used to reconstruct an unbiased contemporaneous queue: retaining on the basis of eventual confirmation uses future information. Do not copy their post-block matching as a trigger at header time either.

The [operator's collector](https://github.com/jhoenicke/mempool/blob/master/mempool_sql.py) writes a timestamp, count, size and base fee per bucket; it classifies using a rate taking transaction ancestry/descendants into account and handles vsize/legacy size fields. Its current source stamps before finishing input parsing and stores a resolution level keyed on UTC minute divisibility (from 1 minute to 1 day). Do not assume the same implementation for the whole historical period, exact publication at sample timestamp, or that a downsampled chart is an hourly average. The [operator's explanation](https://test.jochen-hoenicke.de/queue/fee/) also notes that the queue is local to the node. Network-wide fee and queue measurements are different objects.

## What qualifies a later experiment

1. Recover a dated, **pre-2022 only** operator export or the contemporaneously collected aggregate data with bucket and resolution metadata. Verify that timestamps are original node captures, not bucket-window labels shifted after period close. A long-chart render or a dataset of only eventually mined transactions is insufficient.
2. Use volume in fee bands or same-source adjacent snapshots only; mark missing/stale readings rather than forward-fill holes. If resolution changes, compare a common grid or separate regimes. Log the strictly historical queried intervals, count and maximum gap, bucket units, capture/update provenance and hashes before fitting.
3. Hypothesis to freeze after coverage: rising high-fee share while the low-fee queue stays stable may provide a different correction from market-return shape alone. First compare pressure against total-queue dynamics, a delayed identical feature, and CUT/TWIN on fixed common origins. Join only readings complete before the origin with a conservatively documented lag. Separate directional score, number of decisions changed, and any oracle diagnostic.

No data file or current reading was downloaded in this audit. In particular no post-2021 data, price feedback, predictive score, order, or assumption of an immediately public historical timestamp was used.
