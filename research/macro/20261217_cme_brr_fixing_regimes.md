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

## Calendar-only placebo preflight

From the filing's first constituent dates (14 November 2016) through 31 December 2021 inclusive, there are 1,874 calendar dates, without asserting a received print on every date. Europe/London places the first eligible hourly origin (conservative next full-hour convention) at **16:00 UTC on 1,071 dates and 17:00 UTC on 803**. A fixed 16:00 UTC origin would be an hour too early for this convention on 42.85% of these dates; fixed 17:00 UTC would be late on 57.15%. This is solely a calendar computation, not a finding of data leakage in another backtest. On comparing placebo schedules, match day of week, winter/summer and venue regime so that the fixing indicator is not merely a time-of-day or seasonal proxy.

## Archive access boundary

The [administrator's historical values API documentation](https://docs.cfbenchmarks.com/api/rest/historical-values/) requires entitlement both for the particular index and the historical data stream; the latest published value on that endpoint may be delayed by up to 15 minutes. A timestamp carried by the value is not proof of when a subscriber received it, and current documentation cannot guarantee past endpoint delivery. The [public index page](https://www.cfbenchmarks.com/data/indices/BRR) describes the benchmark; it has not supplied a usable receipt-timestamped pre-2022 export for this trial. Do not fetch a default current chart: it would overlap the closed reserve. No new account, authorization, cost, or data purchase is needed to continue assessing existing pre-2022 trade files; reconstitute a proxy only where historical instrument and venue eligibility are actually known.
