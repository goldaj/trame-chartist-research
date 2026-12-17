# BTC J+1 volume/displacement timing: underperformed TWIN

On the frozen 364-day monitoring cohort (731 training), **49.719%** balanced accuracy vs **55.838% TWIN** (−6.119 points, 48 errors corrected and 70 new errors). The calendar-week interval [−11.641,−0.783] points and row-block interval [−11.055,−0.588] both favor TWIN. The first and second halves were also negative (−7.772 and −4.378 points).

The earliest-positive-volume comparator scored 52.785% and the lagged candidate 52.516%, also below TWIN. Maximum-bin timing may be too coarse to infer directional pressure; the data measure aggregate volume, not aggressor direction. No variant promoted or tuned. All 364 monitor origins shared the exact chronological cohort, no missing daily intervals, with 26/27 nonempty UTC week blocks.

[Protocol](PROTOCOL.md) · [Replay](replay.py): `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 30 python replay.py ROOT`. Cache and 2018–2021 sources have the same recorded SHA-256 values as the [prior ordered-excursion diagnostic](../20261217_trame_j1_ordered_excursion/REPORT.md). No reserve access, trading or raw-data redistribution.
