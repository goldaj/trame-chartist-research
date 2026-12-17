# Kraken BTC/USD pre-2022 trade tape: timestamp availability check

This is a source qualification for the [London-fix proxy](20261217_cme_brr_fixing_regimes.md), not a market prediction. The [official Post-Trade Data endpoint](https://docs.kraken.com/api/docs/rest-api/get-post-trade) accepts `symbol`, `from_ts`, `to_ts` and a cap of 1000. From the Dot cloud, bounded BTC/USD requests on the five-minute windows below returned HTTP 200; no prices are published and no 2022–2026 records were requested.

| Date | UTC block | Trades returned | Exact string equality of trade and publication timestamps |
|---|---|---:|---:|
| 2017-01-03 | 15:00–15:05 | 5 | 5 |
| 2019-08-30 | 14:00–14:05 | 44 | 44 |
| 2020-12-24 | 15:00–15:05 | 71 | 71 |
| 2021-08-31 | 14:00–14:05 | 301 | 301 |

Both `trade_ts` and `publication_ts` were returned. All 421 values matched row by row to the encoded precision. This is evidence that the historical export supplies two identically valued fields on these samples, **not** evidence of zero network delay or real receipt at that time. The 1000 cap was never reached here, and all returned trade times were checked against the requested bounds. That does not prove pagination exhaustiveness or historical day completeness.

Kraken was included in the documented BRR panel and is distinct from Bitstamp. These results permit a **single-venue proxy** on appropriately frozen, sufficiently complete pre-2022 Kraken trade tapes, with the preregistered next-full-hour eligibility convention. Do not equate reported publication time to live receipt, or call a Kraken-only result the official BRR. Before fitting: verify bounded pagination with no duplicate trade IDs and no gaps against separately recorded volume on an identified date. No forecast score, private values or account intervention.

## Cursor boundary test

Two consecutive capped pages in the bounded 2021-08-31 14:00 UTC hour had 1,000 records each. Each page was internally unique. Reusing the first `last_ts` returned exactly one overlapping trade, its terminal trade as the first entry on page 2. Thus the observed boundary is inclusive in practice. A replay must deduplicate by trade ID with an equality check and halt on a nonadvancing cursor; never silently drop timestamp ties or infer that the independent five-minute partition agrees. That partition comparison could not be completed because requests to the source were blocked from the current cloud. No new score or reserve access.
