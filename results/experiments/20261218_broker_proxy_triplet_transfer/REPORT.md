# Signed triplet transfer to broker S&P 500 and Brent proxies

Two independent-asset checks after the BTC and gold pilots. Both sources are verified frozen HistData bid-quote H1 archives, not official index or futures settlements, and the delivery timestamps are missing. No prices are copied to this report. Dates at or after 2022 are not used.

Fixed origin 16:00 UTC, target next weekday 16:00 UTC, Monday–Thursday only. Use information through 15:00 UTC, under the explicitly unverified assumption that the past quote bars were delivered by then. Construct 24 within-H1 open–close movements from the latest observed bars (at most five calendar days old), not a contiguous 24-hour price chain. The baseline uses recent available 15:00 weekday close changes; all features have fixed cutoff times. Exclude an origin with insufficient past observations, or when the origin/target quote pair is absent. This second rule selects an evaluable retrospective subset and is not an ex-ante forecasting eligibility guarantee. The previous gold test used a denser archive and is not directly comparable.

Fit price-only heads on 2011–16 and score on observed 2017–21 dates. Comparison is paired within each asset. The 95% delta intervals resample paired weeks.

| Asset | Fit / monitor dates | Price ref | Ordered | Permuted | Net only |
|--|--:|--:|--:|--:|--:|
| SPXUSD broker quote | 194 / 552 | 50.844% | 51.318% | 50.419% | 51.443% |
| Brent BCOUSD broker quote | 844 / 784 | 49.663% | 50.813% | 49.824% | 47.797% |

SPXUSD ordered minus reference +0.474 pp (44 repairs, 46 harms; interval −3.055 to +4.226 pp); the net-only control did slightly better pooled. Brent ordered +1.150 pp (77 repairs, 69 harms; −1.834 to +4.085 pp). Neither is established. SPXUSD lost 1,503 potential origins to past gaps/flat bars and another 47 to an absent endpoint; its monitor has no qualifying 2017 origin. Brent loses 577 plus 91 under the same checks. This is not a robust broadly sampled multi-asset result, not a deployment signal, and does not change the BTC conclusions.

Run `python run.py PATH_TO_ZIP sp500` or `python run.py PATH_TO_ZIP brent`. The two archive SHA-256 checks are embedded in the code.
