# CME CF BRR: London-time reconstruction and venue-regime audit

Source qualification only: no market return fit, no candidate score, no reserve access. The [2021 CME rule filing, printed page 5](https://www.cmegroup.com/market-regulation/rule-filings/2021/4/21-155.pdf#page=6) dates daily publication to November 2016, with a 15:00–16:00 Europe/London calculation window and nominal publication at 16:00 London. It describes 12 equal five-minute bins, pooled spot trade volume-weighted medians per bin, then an equal-weight average of those medians. That is not equivalent to a full-hour VWAP, the last tick, or the median of venue closes.

| First date or change per filing | Historical constituent change |
|---|---|
| 2016-11-14 | Bitstamp, Kraken, itBit, Coinbase, Bitfinex, OkCoin.com (HK) dated in |
| 2017-04-01 | OkCoin.com (HK) suspended |
| 2017-04-14 | Bitfinex suspended |
| 2019-08-30 | Gemini added |

Do not reconstruct the whole period from the five-venue list documented in 2021. Version the venue mapping; quarantine the change date until its effective instant and historical identifiers are verified. Resolve Europe/London consistently: 16 December 2019 16:00 London is 16:00 UTC, whereas 30 August 2019 is 15:00 UTC at the nominal release. Subject to exact reception evidence, use the next full UTC hour as the first eligible H+1 origin, 17:00 UTC in winter and 16:00 UTC in summer. This is a conservative test convention, not a measured dissemination time. At J+1 use only fixes already available at the normal decision time.

**Two checks before testing direction.** Verify initial-vintage published levels and receipt times separately from reconstructing the benchmark. A UI/symbol listing or the historical table does not supply either. Freeze an equal-origin CUT control and one simple single-venue price-only fixing residual. Compare the full panel to a version excluding the target venue and to identical off-time windows; only improvements that survive all three controls could support a venue-specific feature hypothesis. Since Bitstamp and Coinbase were constituents right from the documented launch, BRR itself is not independent of those target venues. If only hourly OHLC is available, a result should be called a proxy and not an independent-venue BRR reconstruction.
