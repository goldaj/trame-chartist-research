# CME BTC positioning during the 2018–19 shutdown: a bounded as-of replay

**Source check only. No prices or forecast labels used.** The five rows in the [publication-date audit](20261217_cftc_cme_btc_release_gate.md) all contain the exact standard CME Bitcoin product (133741, 5 BTC per contract), not another contract of the same exchange. The archived [baseline 2018-12-18 observation](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/deacmesf121818.htm) displays a December 20 footer, whereas the [CFTC shutdown bulletin](https://www.cftc.gov/PressRoom/PressReleases/7864-19) calls December 21 the last publication. Use the later date for admission; a footer is not itself a release timestamp. Both imply the data were available before the start of this check, so the inconsistency does not affect the figures below.

| Snapshot | Conservative publication date | Net noncommercial / open interest |
|---|---|---:|
| 2018-12-18 | 2018-12-21 | −8.075% |
| 2018-12-24 | 2019-02-01 | −7.389% |
| 2018-12-31 | 2019-02-05 | −7.929% |
| 2019-01-08 | 2019-02-08 | −6.403% |
| 2019-01-15 | 2019-02-12 | −3.175% |
| 2019-01-22 | 2019-02-15 | −5.928% |

Replay the 41 UTC midnight origins from Dec. 23 through Feb. 1 inclusive; use only the last snapshot whose entire New York publication date has elapsed. Compare a synthetic fixed three-day delay that assigns the notional release to observation date +3, then admits on the following UTC date. The shortcut changes the selected snapshot at **37 of 41 origins**. The official-availability replay stays at −8.075% throughout (the first post-shutdown snapshot is not in this UTC window under the conservative clock). Maximum absolute difference to the shortcut is **4.901 percentage points**; the sign never flips in this sample. This diagnostic demonstrates leakage from an incorrect clock, not a directional signal. Do not mix reporting families or reconstruct level from published changes across unchecked or differently labelled dates.
