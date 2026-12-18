# U.S. Treasury nominal 10-year auctions: dated vintage gate

**Source test only.** Auction demand indicators may expose a rates/liquidity event rather than another BTC price transform. This does not report a BTC score. All audited releases were published with 2021 dates; the 2022–2026 forecast reserve was not opened.

| Result PDF release date | Term printed on result | High yield | Accepted median yield | High−median (basis points) | Bid-to-cover |
|---|---|---:|---:|---:|---:|
| [2021-08-11](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210811_2.pdf) | 10-Year Note | 1.340% | 1.315% | 2.5 | 2.65 |
| [2021-09-08](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210908_2.pdf) | 9-Year 11-Month Note | 1.338% | 1.288% | 5.0 | 2.59 |
| [2021-10-12](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211012_3.pdf) | 9-Year 10-Month Note | 1.584% | 1.540% | 4.4 | 2.58 |
| [2021-11-09](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211109_1.pdf) | 10-Year Note | 1.444% | 1.370% | 7.4 | 2.35 |

Match on issue/reopening family plus CUSIP and result body, not filename suffix: [Oct 12 file number 2](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211012_2.pdf) is a 3-year result (0.635% high yield, 2.36 bid-to-cover) from the same date; the intended reopening is file 3. A literal filter for residual term “10-Year” would discard both reopenings. On September 8 the printed 2.59 ratio divides $98,573,173,100 by $38,000,003,100 and excludes the $4,046,366,600 SOMA add-on in the accepted total; using the latter denominator would give about 2.34. Use issuer definitions rather than silently mixing headline fields.

Treasury's [auction guide](https://www.treasurydirect.gov/research-center/history-of-marketable-securities/auctions/auctions-indepth/) says competitive bids usually close at 13:00 Eastern and bids are reviewed up to the deadline. None of the four result covers certifies the exact timestamp of public availability, so neither the deadline nor the date-only publication field in the [Treasury auction dataset](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/auctions) is an H+1 event timestamp. Admit next UTC midnight only for a conservative J+1 prototype, and leave same-day/hour marks blocked until an original release clock or timestamped dissemination archive is verified. For December holidays, use the actual issuer date.

Do not call high−median the **auction tail**, which requires the contemporaneous when-issued yield separately (not found or used here). These are different signals. Before fitting: expand the issuer-vintage calendar across training, retain new-versus-reopening and amount regimes, use only previous eligible auctions for standardized surprises, normalize bid-to-cover and dispersion jointly only after source clocks are proven, and test a matched-calendar placebo alongside TWIN. Four linked values are a source qualification, not evidence of directional predictability.
