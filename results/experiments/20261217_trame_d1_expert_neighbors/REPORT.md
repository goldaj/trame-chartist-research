# BTC J+1: nearest disagreement patterns do not give a robust gain

The token was a six-expert vector of prior-centered logits. For the main rule, the token was reflected into TWIN's predicted direction. A causal archive allowed each realized label only once, behind a full extra UTC day, and looked for 37 or more TWIN errors among 64 nearest historical tokens. Future-label mutation verified preceding forecasts were unchanged.

| Method | Balanced accuracy | Paired change (pp), weekly 95% interval | Repairs / harms |
|---|---:|---:|---:|
| Unchanged TWIN | 56.317% | reference | 0 / 0 |
| Reflected, online archive | 56.467% | +0.150 [−0.657, +0.942] | 5 / 4 |
| Reflected, frozen archive | 56.167% | −0.150 [−1.664, +1.353] | 17 / 18 |
| Unreflected, online archive | 56.752% | +0.435 [−1.174, +2.016] | 20 / 14 |

On 731 identical monitor dates, the proposed reflected/online version changed only nine decisions. The unreflected comparator's larger pooled gain was +0.994 points in 2020 but −0.108 in 2021, so it is not selected. No interval excludes zero and the independent 2022–2026 reserve remains closed. The result does not show that learning after the true label is ineffective in other geometries; this geometry supplies too few reliable improvements.

Protocol and script frozen in 0de784e36228be5f9512fe1261b8680aaced53d2. Reproduce with `python run.py <pre-2022-TWIN-npz>`. 4,096 paired weekly draws, seed 92619. Source probabilities are not published.
