# BTC: relative equity/index options activity

Extends the earlier [Cboe daily market statistics](https://www.cboe.com/us/options/market_statistics/historical_data/) put/call experiment to the total option-contract count, not dollar notional. On the exact same pooled historical 2018–2019 partial archive dates (after TRAIN-only fit in 2017):

| Horizon | Origins | Frozen reference | Refit score alone | Put/call skew | Relative total activity | Combined |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| H+1 | 15,457 | 57.107% | 57.019% | 56.942% | 56.992% | 56.936% |
| J+1 | 645 | 51.340% | 51.824% | 50.304% | 49.017% | 48.209% |

At J+1 the combined adjustment is −3.131 points with paired 90% interval [−5.453,−0.621]. It does not improve the frozen model or a simple score refit at either horizon. These results concern a different, earlier exploratory sample, not the current 2020–21 reference comparison.

For each Cboe equity/index report, check PUT+CALL=TOTAL. Use differences of log put/call and differences of log TOTAL across the two report types. Each gets trailing 20-session median deviation and one-session change; compare equal source/cohort logistic models. Availability is deliberately approximated by date+2 UTC days with a fixed maximum age of five days, as in previous discovery; this does not authenticate receipts or first prints, so performance is exploratory and should not be used in a confirmatory comparison. No 2022–26 reserve file or observations used. The four input arguments are two archived Cboe CSVs and the frozen hourly and daily banks, as documented by `replay.py --help`; metrics record the CSV digests. Only aggregate outputs are published.
