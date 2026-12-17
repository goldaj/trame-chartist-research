# Settled funding does not fix expert selection

**No directional improvement.** Compared three fixed disagreement gates on the same 2021 forecast dates after fitting in 2020; read [protocol](PROTOCOL.md). The corpus contains 2,193 rows in 24 monthly Binance public funding archives, with the distributor hashes checked. Funding joined by the exact millisecond timestamps minus a one-hour buffer from the forecast origin; required three settled rates and discarded cases where the latest was more than 16h old relative to the join cutoff. That staleness cap is an additional conservative implementation detail. The historical archive establishes the calculation timestamp, not measured live reception. No 2022–2026 reserve data were read.

| Horizon | Baseline | Price gate | Price + funding clock | Price + settled rates and clock | Funding repairs/harms |
|---|---:|---:|---:|---:|---:|
| H+1 (8,759 hours) | 53.813% | 53.711% | 53.724% | 53.757% | 46 / 50 |
| J+1 (364 days) | 55.838% | 55.838% | 52.211% | 51.356% | 29 / 45 |

At H+1, the full gate is −0.056 pp versus CUT (paired interval [−0.272, +0.167]), negative in both halves. It improves only +0.046 pp over the price gate ([−0.158, +0.252]). At J+1 both the clock and funding gates degrade; the full gate is −4.482 pp versus TWIN and vs the unchanged price gate (paired interval [−8.976, −0.543]), with declines in both halves. Intervals use 1,000 circular time-block draws of 168 hourly or 28 daily rows. These are exploratory sample estimates, not market-wide effects.

Do not retain this gate. In particular do not interpret a marginal comparison to the weaker H+1 price gate as evidence the signal improved on CUT. The daily sample suggests the clock feature itself can cause most of the damage; quoted rates are not necessary for that deterioration. This does not rule out independently timestamped futures position or order-book data.

Run `python replay.py /path/to/trame-btc`. Input banks must match the pinned digests in the script. Only aggregate outputs are published.
