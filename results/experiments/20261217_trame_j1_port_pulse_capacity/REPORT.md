# Port release pulse cannot close the BTC J+1 gap on this cohort

This is an opportunity bound, not a directional signal. On 364 matched 2021 origins (178 down, 186 up), the eleven [dated bulletins](../../../research/data_quality/20261216_port_la_teu_release_pilot.md) activate eleven distinct origins after the time guard. TWIN is **55.838%**. Eight event-day labels were down and three up. TWIN was wrong on only two event origins, one of each class.

If every error at those origins were corrected with perfect hindsight, balanced accuracy would reach **56.388% (+0.550 point)**. Even the looser count-only ceiling (all eleven flips repair errors in the rarer class) is **58.928%**, below 60%. This rules out closing the gap through this specific one-origin activation logic in this cohort; it does not rule out an earlier/different vintage or multi-day windows. No actual forecast was fitted, no throughput data or reserve labels were used.

[Protocol](PROTOCOL.md) · [Replay](replay.py), run with `python replay.py ROOT` against the pinned historical daily39 cache (SHA-256 recorded inside the script). Time guard uses next local midnight in Los Angeles, followed by the first UTC daily origin. No trading or raw market data redistribution.
