# NY Fed secured funding spreads: sparse variation and regime shifts

The New York Fed publishes the nested TGCR, BGCR and SOFR measures. The difference of their reported medians is not the median rate of the newly included trades. See the [official methodology and release rules](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates).

I retrieved the bounded [2020](https://markets.newyorkfed.org/api/rates/secured/all/search.json?startDate=2020-01-01&endDate=2020-12-31) and [2021](https://markets.newyorkfed.org/api/rates/secured/all/search.json?startDate=2021-01-01&endDate=2021-12-31) official API results. Filtering separately to TGCR, BGCR and SOFR and matching the effective date yields 251 and 250 complete groups. There are no nonempty revision markers on those 1,503 series rows in this endpoint response; that is not independently authenticated first-vintage evidence. Do not mix in the separate SOFRAI index/average rows.

| Effective-date regime | Sessions | SOFR−BGCR nonzero | BGCR−TGCR nonzero |
|---|---:|---:|---:|
| 2020 | 251 | 225 positive | 1 |
| 2021 through June 16 | 114 | 44 positive | 0 |
| June 17 through September 22, 2021 | 68 | 0 | 0 |
| September 23 through year end, 2021 | 68 | 5 negative | 0 |

SOFR−BGCR ranged 0 to +4 basis points in 2020, and -2 to +4 in 2021. Dates for the latter regime boundaries come from the previously audited ON RRP policy changes; coincidence is not causal evidence. Nearly all BGCR−TGCR days coincide, so fitting this spread alone would mainly model noise, and training on 2020 would encounter a materially different SOFR−BGCR distribution in 2021.

The [2021 ARRC user guide](https://resources.newyorkfed.org/medialibrary/Microsites/arrc/files/2021/users-guide-to-sofr2021-update.pdf#page=5) says the effective date is the previous business day's transaction date, with publication near 08:00 New York time and possible correction near 14:30. Therefore an as-of predictor must apply the source trading calendar, then the documented publication or revision buffer, and must not align the latest download to the effective day's UTC close as if known then. Before modelling, consider a robust distribution contrast using matched reported percentiles and a calendar/regime witness, rather than tuning the largely zero spread. No price labels, forecasts or reserve access.
