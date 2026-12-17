# J+1: forward-only selector and the fixed two-vote control

The fixed **two-or-more opposing votes** rule scored **60.667%** balanced accuracy on 365 matched 2020 days, vs **56.832%** for TWIN (+3.835 points). It corrected 50 and harmed 39 calls. Both halves were positive (+3.225 and +5.326 points), but the paired UTC-week interval is **[−1.249,+8.932] points**. This exceeds 60% on one exploratory cohort, **not an independent confirmation or a model promotion**. We had already used 2020 in other TRAME work. The candidate must be replicated with the same rule and an explicitly controlled forecast clock.

| Rule | Balanced accuracy | Paired improvement | Correct / harmful changes |
|---|---:|---:|---:|
| TWIN | 56.832% | 0 | 0 / 0 |
| Five-field logistic selector | 58.526% | +1.694 pt | 41 / 32 |
| Flip at two or more opposing votes | 60.667% | +3.835 pt | 50 / 39 |

The logistic selector lost 0.779 point in the first half, gained 4.791 in the second, and its paired interval is [−2.043,+5.791] points. The matched blind allocations at the logistic selector's flip budget had a 56.776% mean; 19% scored at least as well as that selector. Those allocations match the **logistic** selector's budget, not the two-vote rule; no same-budget significance claim is made for the latter.

2019 router fit: 363 common origins, 109 eligible. On 2020 there were 365 common origins and 190 eligible. Experts used 362 warm-up origins for 2019 predictions and 727 chronological fit origins for 2020. All scales and model parameters fit on pre-2020 data; no 2021 prices or labels entered the fits. Undefined vote corrections were kept as TWIN, not abstentions. The 2022–2026 reserve was not opened. Run `python replay.py <pinned-script-directory> <local-bitstamp-and-twin-corpus>` using the pinned source files in the prior complementarity audit. The replay emits aggregate results only.
