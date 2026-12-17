# Coin Metrics mining data: completion markers do not certify historic receipt

The [Coin Metrics community BTC archive](https://github.com/coinmetrics/data/blob/master/csv/btc.csv) exposes `BlkCnt`, `HashRate`, `AssetCompletionTime` and `AssetEODCompletionTime`. It is a useful candidate for a block-count or mining-rate feature distinct from price. The daily-updated archive is [CC BY-NC 4.0, Coin Metrics](https://github.com/coinmetrics/data#license); no source data are redistributed here.

For the fetched file, read only the pre-2022 prefix (SHA-256 `61a054d550e1d39e547deaf8c04d4feea75f01e9139d947e4f4d5fb1f9017e1a`, accounting for the raw line endings). Decode the two markers as Unix seconds; compare each to the row date +2 days at 00:00 UTC. Counts with later markers:

| Labeled year | Rows | Completion later | EOD completion later |
|---|---:|---:|---:|
| 2017 | 365 | 365 | 365 |
| 2018 | 365 | 365 | 365 |
| 2019 | 365 | 365 | 365 |
| 2020 | 366 | 366 | 366 |
| 2021 | 365 | 55 | 55 |

Every 2017–20 completion marker falls on 2021-02-26. For the 2020-06-01 row both markers are 1614337766 (2021-02-26 UTC). This clustering suggests bulk processing or reprocessing; **it is not proof that the underlying chain information was historically unavailable**. The archive's markers cannot support a claim that the current rows were available within two days throughout this panel. They must not be used as economic features or naïvely discarded in a way that removes the training years while preserving much of the test.

The public GitHub commit-list queries for this path before four historical boundaries (in 2020–21) returned no candidate commit through the API. This does not establish that no historic copy exists elsewhere. Prefer a separately dated source snapshot or a block-height/first-seen reconstruction with explicit reporting-time limits. This audit produced no BTC directional score and did not open the reserve.
