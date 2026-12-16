# BTC H+1 volume-clock segmentation: no additional decisions

Follows the frozen [protocol](PROTOCOL.md). **53.886% balanced accuracy** on 8,658 matched monitoring hours, exactly the same predictions as CUT. The 30-minute split and the one-hour-delayed volume split also returned the same CUT decisions, so there were zero repairs and zero new errors for every arm in 2021. Every paired delta equals zero in both half-years and both bootstrap methods (1,000 draws each). This is not a claim that the true effect is exactly zero; the fixed gate changed no observed decision.

8,582 matched training hours. 90/51 cuts outside the allowed minute range in the 2020/2021 sources; requiring an eligible preceding hour for the delayed comparator also affects coverage. The matched 2021 origins had 49 gaps; the UTC sampling used 26/27 nonempty seven-day blocks within the two half-years, without compressing time into a continuous row count. The global historical CUT headline is unchanged.

Source chain: [pinned archive mirror](https://github.com/alessiostomeo/btc-cycle-data/blob/b57f460fab1afb82705eb813cee2ef4afb1f6848/README.md), [upstream source manifest](https://github.com/ff137/bitstamp-btcusd-minute-data/blob/main/data/original/source-manifest.json), [original data description](https://www.kaggle.com/mczielinski/Bitcoin-historical-data) specifying volume in BTC. The upstream mirror warns that some flat zero-volume minutes are reconstructed. They contribute zero to the volume clock; positive volumes are not reconstructed by this test. No raw-data redistribution, trade, or 2022–2026 data.

Run the linked [replay](replay.py) against the approved private historical root with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 30 python replay.py ROOT`. Source bytes (SHA-256):
- 2020: `cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532`
- 2021: `3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70`
