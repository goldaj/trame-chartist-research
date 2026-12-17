# BTC J+1: implied commodity volatility did not improve TWIN

The [predeclared comparison](PROTOCOL.md) used Cboe gold and crude-oil ETF implied volatility (GVZ and OVX) relative to broad equity implied volatility (VIX), not gold or oil price returns. All models used 1,094 training rows and the same 731 monitoring dates (2020–21), including 236 TWIN/Daily disagreements. Volatility features lagged at least two calendar days relative to the forecast origin. The 2022–26 reserve was not used.

| Method | Balanced accuracy | 2020 vs TWIN (pp) | 2021 vs TWIN (pp) | Repairs / harms |
|---|---:|---:|---:|---:|
| TWIN | 56.317% | 0 | 0 | 0 / 0 |
| Margins only | 53.249% | −2.779 | −3.495 | 70 / 79 |
| VIX control | 55.091% | −1.192 | −1.407 | 52 / 52 |
| Commodity + VIX | 54.423% | −2.061 | −1.780 | 17 / 27 |

Commodity volatility was −1.894 pp versus TWIN (paired interval [−3.822,−0.198]) and −0.668 pp versus VIX ([−3.107,+1.738]). VIX alone was less harmful than margins-only, but still below TWIN. The promotion rule fails; this does not exclude other commodity features, lags, or a separately tested calendar release design.

Sources: [GVZ](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv), [OVX](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/OVX_History.csv), [VIX](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv). These are retrospective publisher files, not authenticated original market vintages. [Code](pilot.py) and [input-prefix fingerprints and metrics](metrics.json); no market data redistributed.
