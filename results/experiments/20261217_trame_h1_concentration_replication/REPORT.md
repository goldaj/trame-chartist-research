# Concentration lag does not replicate in 2019

The fixed lagged-token design from the [2021 diagnostic](../20261217_trame_h1_concentration/REPORT.md), refit on 8,758 2018 hours, did not change any decision among 8,760 matched 2019 origins. Its balanced accuracy was the same **57.282% as CUT**. This does not replicate the small 2021 improvement. Identical predictions imply mechanically zero bootstrap differences here, not a population-level confidence claim.

The immediate token scored 56.580% (−0.707 point, 202 repairs/271 harms); paired week 95% delta [−1.265,−0.131] points. The concentration-free witness scored 56.587% (−0.695 point). Origins exactly Jan 1 00:00 through Dec 31 23:00 UTC, with no gaps and 27 nonempty calendar week buckets per half. The implementation uses an explicit terminal origin fence to enforce the preregistered monitoring year. This was a disjoint diagnostic for this token, not validation on a fresh research reserve. No promotion or tuning.

[Protocol](PROTOCOL.md) · [Replay](replay.py). Input SHA-256: 2018 `5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822`; 2019 `0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c`. Same pinned CUT cache. No 2022–2026 data or trading.
