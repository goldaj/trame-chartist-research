# Auction data audit removed the apparent hourly gain

**Do not promote the demand feature.** The original API-only fit looked promising at H+1. Checking the underlying releases found two 2019 training events that were not ordinary nominal 10-year auctions: [a small contingency exercise](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/BPD_SPL_20190620_4.pdf) and [a three-year issue](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20191105_2.pdf) whose original term misleadingly reads 10-Year. The correct filter also needs `inflation_index_security=No`: TIPS can have the API type Note. The cleaned series has 120 events in 2012–2021, 12 every year. [One official 2021 release](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211208_2.pdf) reproduces the reported cover and accepted-volume fields.

| Corrected event windows | Test rows / auctions | Unchanged reference | Reference refit | Current demand | Previous auction |
|---|---:|---:|---:|---:|---:|
| H+1 | 1,152 / 24 | 54.055% | 54.720% | 54.688% | 55.521% |
| J+1 | 48 / 24 | 66.667% | 45.833% | 56.250% | 56.250% |

These are matched balanced accuracies, not whole-market figures. Compared with unchanged CUT, the H+1 feature gives +1.491 points in 2020 and −0.236 in 2021. Pooled +0.633 point has a paired auction-block 90% interval [−0.861,+2.083]. Against the same model with no auction fields its incremental change is −0.032 point [−1.507,+1.404], and the previous-auction witness does better. There are 87 repairs and 80 harms vs unchanged CUT; across the complete 17,520-hour panel that is **55.349% versus 55.308%**. The J+1 score falls on the matched 48 days, which themselves are too sparse to infer a durable daily effect.

The uncorrected 122-event version is retained for transparency: the hourly estimate vs unchanged CUT was +1.119 points with lower bound +0.405 on the same test rows. Only the fitting data changed. That contrast shows why checking an issuer's historical definitions is part of the backtest, not just documentation. The availability stamp remains a conservative two-calendar-day lag, not proven first receipt. **No 2022–2026 data were opened.**

[Protocol and source correction](PROTOCOL.md) · [Downloader](fetch.py) · [Replay](replay.py) · [Clean metrics](metrics.json) · [Unreconciled sensitivity](metrics_before_source_audit.json)
