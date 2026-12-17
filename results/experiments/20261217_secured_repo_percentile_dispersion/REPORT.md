# Secured funding percentile dispersion: source audit

**Source diagnostic only.** No BTC data, targets, score, or 2022–2026 reserve access. Preregister a causal forecasting comparison separately. The [New York Fed rate documentation](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates) defines volume-weighted 1st/25th/75th/99th percentiles over funding transactions. The current [official API](https://markets.newyorkfed.org/static/docs/markets-api.html) returned 501 dates with paired SOFR/BGCR rate records from 2020–2021. Exactly 500 have both complete percentile vectors; 2021-08-05 was excluded, not silently imputed. SOFR includes transactions beyond BGCR's underlying pool; a percentile-width difference measures a difference between two mixtures, not the distribution of the added transactions or a causal policy effect.

For each matched date, subtract BGCR percentile width from SOFR percentile width. Tail width is P99−P1; IQR is P75−P25. Values are in basis points. The calendar regimes are inherited unchanged from the median-only source audit.

| Observation dates | Complete / matched | Nonzero median difference | Equal medians but unequal tail widths | Wider / narrower SOFR tail | Wider / narrower SOFR IQR | Tail-width difference range |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 251 / 251 | 225 | 26 | 224 / 16 | 248 / 0 | −3 to +40 |
| Jan 1–Jun 16, 2021 | 114 / 114 | 44 | 66 | 76 / 18 | 96 / 0 | −2 to +5 |
| Jun 17–Sep 22, 2021 | 67 / 68 | 0 | 55 | 50 / 5 | 61 / 0 | −1 to +4 |
| Sep 23–Dec 31, 2021 | 68 / 68 | 5 | 60 | 64 / 1 | 68 / 0 | −1 to +6 |

The formerly flat median regime is not a flat distribution: the tail widths differ on 55/67 complete dates. IQR width has constant positive sign on most dates, so its sign is not a useful candidate by itself. A future exploratory run could compare the within-training percentile of width versus the median-only model and an age-only control on the same origin set. Use official holiday timing and the first forecast after the next publishing business day at 15:00 New York (after possible 14:30 revisions); do not say this reconstructs an authenticated first print. This is a conservative availability assumption for the archive only. No raw publisher data is redistributed.
