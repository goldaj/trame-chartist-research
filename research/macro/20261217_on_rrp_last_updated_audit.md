# NY Fed ON RRP: historical last-update timestamps do not certify first release

The official NY Fed [Markets Data API](https://markets.newyorkfed.org/static/docs/markets-api.html) returned the [2020 window](https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2020-01-01&endDate=2020-12-31) and [2021 window](https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2021-01-01&endDate=2021-12-31). Filter explicitly by status Results, type Reverse Repo, Fixed Rate, Overnight, and expected regular close 13:15. Do not trust a broad endpoint to distinguish ordinary repo from reverse repo, or aggregate by date before filtering operation subtypes.

| Window | All returned records | Regular matching dates | Additional overnight fixed-rate RRP rows at 10:00 | Regular last-updated on a later date | Same-day median / 95th / max offset after close |
|---|---:|---:|---:|---:|---:|
| 2020 | 619 | 251 | 2 | 2 | 45 s / 191 s / 1,018 s |
| 2021 | 508 | 250 | 1 | 3 | 52 s / 228 s / 5,034 s |

There are no duplicate dates after the regular-close filter. The extra 10:00-close records fall on 19 February 2020, 18 November 2020 and 23 June 2021. Dates with a later update: 9 April and 2 July 2020, 1 April 2021 (all stamped 27 September 2023), and 3 and 10 September 2021 (both stamped 16 September 2021). The visible `lastUpdated` is not a guaranteed first publication or unchanged initial value; the returned date-time strings carry no explicit UTC offset. Same-date differences in the table compare wall-clock differences only. A 15-minute publication cushion would also be early for at least one regular same-day last update in each year. Result times cannot be assigned blindly to the advertised close.

**Source admission:** quarantine the five later-updated records and all non-regular operations for any initial as-of backtest; don't replace them with zero and don't admit updated 2023 data under the pre-2022 gate. Keep a distinct age/missingness flag. Obtain independent contemporaneous receipt or version evidence before claiming first-available H+1 data. Even for a conservative J+1 test, document how same-day values and revision risk are handled. No BTC labels, forecasts or score in this audit.
