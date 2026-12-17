# BTC H+1 first barrier hit: no durable directional gain

The [frozen protocol](PROTOCOL.md) used 8,757 training and 8,759 monitoring hours. CUT was 53.813%. The first-exit token scored **53.854% (+0.041 point)**, correcting 53 decisions and introducing 48 errors. The paired UTC-week 95% interval was [−0.186,+0.271] percentage points (168-row interval [−0.213,+0.272]). First and second 2021 halves were +0.186 and −0.102 points. The edge does not reproduce even on the two halves; no threshold change or promotion.

The terminal-sign control using the same latency and two-barrier fields scored 53.379% (125 repairs, 159 harms). The one-hour-lag token did not change CUT decisions. All arms used identical UTC origins; this cohort had no gaps and 26/27 nonempty calendar blocks by half. No reserve access or trading.

[Replay](replay.py): `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 30 python replay.py ROOT`. Approved sources and CUT cache are pinned to the same SHA-256 digests as the preceding [volume-clock diagnostic](../20261216_trame_h1_volume_clock/REPORT.md). The 2021 sample runs from 2021-01-01 00:00 UTC through 2021-12-31 22:00 UTC, inclusive.
