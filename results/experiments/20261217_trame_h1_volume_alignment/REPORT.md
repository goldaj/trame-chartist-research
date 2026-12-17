# BTC H+1 volume alignment: less accurate than CUT

The ten-highest-volume-minute token delivered **53.699%** balanced accuracy on 8,752 matched 2021 monitoring origins, against **53.799% CUT** (−0.100 percentage point). It corrected 39 CUT errors and introduced 49. The paired UTC-week 95% interval was [−0.284,+0.078] points; the 168-row interval was [−0.282,+0.082]. Both calendar halves were negative (−0.120 and −0.081 points). The early-ten control did not change CUT; the lag control gained +0.017 point overall but reversed by half and has a wide interval. No promotion or tuning.

There were 8,755 training origins and three monitor gaps (26/27 nonempty UTC-week bins). The strictly positive-volume count filtered two 2020 and four 2021 complete hours; the matched lag requirement also filters adjacent origins. Minute-sign votes do not represent actual buyer/seller initiation.

[Protocol](PROTOCOL.md) · [Replay](replay.py). Use `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 30 python replay.py ROOT` with the same pinned cache and two historical source file digests as the [first-exit test](../20261217_trame_h1_first_exit/REPORT.md). No reserve access, raw data distribution or trading.
