# BTC J+1: directional variance clocks

Give positive and negative squared log returns two separate clocks. On the last closed Bitstamp day, computed using 288 five-minute returns ending before the forecast origin, take their weighted mean positions in the day. Their difference describes which direction concentrated its variation later. The associated signed variance imbalance is fitted separately. A same-returns permutation counterfactual preserves the variance totals but reassigns clock positions. A missing positive/negative side yields zero timing, not a treated row. This is a fixed exploratory correction, not a deployability claim.

Shared frozen TWIN anchors and label bank (hash checked), 365 chronological TRAIN days in 2019, 731 identical monitoring origins in 2020/21. Model adjusts the frozen TWIN score-minus-prior with standardized terms and score interactions. The inputs, scaler, and 0.05 ridge are fixed without monitor tuning. The archive reserve was never read; paired weekly bootstrap, 1,000 draws at seed 172039.

| Model | Balanced accuracy | Paired delta (pp) | Repairs/harms |
|---|---:|---:|---:|
| Original TWIN | 56.317% | 0 | 0/0 |
| Imbalance only | 55.661% | −0.656 | 39/45 |
| Imbalance + observed timing | 55.097% | −1.220 | 60/66 |
| Imbalance + permuted timing | 54.555% | −1.762 | 42/57 |

The observed order beats this one permutation, but loses to imbalance alone and to original TWIN in both years. Its interval against TWIN is −4.586 to +1.970 pp. No candidate retained; the 60% objective is not confirmed.
