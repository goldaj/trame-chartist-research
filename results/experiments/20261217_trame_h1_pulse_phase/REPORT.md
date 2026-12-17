# H+1 pulse phase: closer, but no gain versus CUT

The [frozen protocol](PROTOCOL.md) was committed at 2490f6a94e0b73c1c269ae6607539fd82ea2ce3c, before computation. Exact same 8,758 TRAIN origins and 8,759 historical MONITOR origins as the leave-one-packet study.

| Rule | Balanced accuracy | Paired change vs CUT | Repairs / harms |
|---|---:|---:|---:|
| CUT | 53.813% | reference | 0 / 0 |
| Hour sign + strongest packet sign | 53.590% | −0.223 pt | 118 / 134 |
| Same token + strongest packet phase | 53.700% | −0.113 pt | 149 / 159 |

Timing reduces the deficit versus the matched no-phase control, but both half-years remain negative against CUT (−0.117 and −0.110 pt). The paired week-block interval for the phase arm is [−0.486,+0.266] pt, crossing zero. The primary condition for retention is not met. The historical evaluation is exploratory. The 2022–2026 reserve was not opened; no orders.

Replay `python replay.py /path/to/frozen/trame-artifacts`. It validates the comparison SHA, verifies timestamp cutoffs, and emits both input hashes and aggregate metrics without exposing prices.
