# J+1: causal daily word of new records

**No advantage over TWIN.** The primary grammar that uses the most recent high/low record reached **52.311%** balanced accuracy against **55.838%** for same-origin TWIN (−3.528 percentage points). It repaired 58 decisions and harmed 70; both half-years lost (−5.580, −1.513 points). The paired week interval is [−9.498,+2.183] points, so this is not a precise estimate of the size of the loss.

| Arm | Balanced accuracy | Paired delta (points) | Repairs / harms |
|---|---:|---:|---:|
| TWIN | 55.838% | 0 | 0 / 0 |
| Ordered record word | 52.311% | −3.528 | 58 / 70 |
| Terminal-return sign | 54.543% | −1.296 | 16 / 21 |
| Unordered record balance | 51.078% | −4.760 | 49 / 65 |
| One-day delayed record word | 54.534% | −1.305 | 15 / 19 |

731 TRAIN and 364 MONITOR origins; the MONITOR runs Jan 1 through Dec 30, 2021 UTC, with no gaps. This is a fixed exploratory experiment, not evidence against every possible use of intraday records. No variant is promoted or tuned; the post-2021 reserve stayed closed.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python replay.py trame-btc` with the existing licensed/local files. The replay verifies the fixed TWIN SHA-256, emits the independent minute-file hashes, asserts strict timestamp ordering and the pre-2022 fence, and uses 26/27 UTC week blocks with 1,000 paired draws per method (seed 20261216).
