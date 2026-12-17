# BTC J+1: Treasury ten-year auction activation ceilings

The [frozen protocol](PROTOCOL.md) was committed before replay at `77cf3b3ec24393541ff88377959bdb623791d21c`. Official original-result dates are pinned to the [source-audit version](https://github.com/goldaj/trame-chartist-research/commit/cdaa5e0a88b5bf9156df9a4fde613ded9be72c2c). Twelve receipts are admitted on a conservative date-only clock: first UTC daily origin at or after the following New York midnight. No rate, bid-to-cover or other auction value was used.

All scores are balanced accuracy. The frozen TWIN panel has 364 consecutive BTC forecast origins from 2021-01-01 through 2021-12-30 UTC, with 178 down and 186 up targets. Its baseline is **55.838%**.

| Fixed window | Covered origins | Covered down/up | TWIN errors down/up | Perfect correction with known answers | Count-only bound |
|---|---:|---:|---:|---:|---:|
| First origin only | 12 | 7/5 | 3/3 | 57.488% | 59.209% |
| First three origins | 36 | 21/15 | 7/9 | 60.224% | 65.951% |

The one-day window cannot reach 60%, even with the looser count-only bound. The three-day window clears 60% only as a **hindsight ceiling**; all sixteen covered mistakes have to be fixed without any harm for even this sample to cross 60%, since the lightest single lost correction costs more than its 0.224-point margin. Neither result establishes directional information. The masks were fixed and are not retuned; no reserve was read.

Replay with `python replay.py /path/to/frozen/trame-artifacts` (Python with NumPy and IANA zone data). The script verifies the private frozen prediction artifact hash, complete cohort, target counts and cutoff; only aggregate output is published. No training, price disposal, trading action, or statistical confirmation.
