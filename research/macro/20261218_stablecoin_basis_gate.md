# BTC cross-venue difference: separate USDT depeg from venue basis

**18 December 2026. Data provenance and sign/unit check only; no market series, forecast score or 2022–2026 reserve access.**

[Kraken announced USDT/USD on 29 March 2017](https://blog.kraken.com/product/kraken-announces-support-for-crypto-dollar), making a direct fiat/stablecoin observation plausible during most of TRAIN. This establishes that the pair existed, not that any particular pre-2022 hour has a clean archived quote or event time. The recent catalogue publishes mixed historical archives through the reserve, which were not downloaded in this cycle. No carry-back before listing, no claim of continuous H+1 or J+1 coverage.

Separate two features at alignment time:

1. Peg pressure = log(USDT/USD), observed on the independent direct fiat pair, accompanied by spread, time since observation and missingness.
2. Venue residual = log(BTC/USDT) + log(USDT/USD) − log(BTC/USD) across synchronized markets. It is an adjusted cross-venue basis, not an arbitrage quote or a guaranteed actionable price.

Synthetic control: 100,000 USDT/BTC, 0.99 USD/USDT and 99,000 USD/BTC imply **zero** adjusted basis. Setting the peg to 1 falsely implies **+100.5 basis points in log units** (10,000 × log(100000/99000)). The numerical check isolates a denominator artefact, not an historical anomaly.

**Gate to a matched-origin test.** Obtain disjoint pre-2022 files and verify timestamp meaning and coverage at exchange level. Join three quotes strictly as of each BTC origin; stale or missing legs stay missing, including earlier periods without that feed. Predefine max age and identical availability masks, and compare BTC-only, the unadjusted spread, peg only, adjusted basis only and both. Use an age/missingness-only control and time-shifted direct-price control. Use distinct pricing venues, reconstruct leave-target-out when possible, and report how much apparent basis vanishes upon conversion. Repeat on a second USD venue before a signal claim. Causal alignment and directional value are not established here.
