# J+1 two-vote gate: exact repair–harm tradeoff

**Diagnostic using known outcomes, not a forecast.** This uses only the aggregate counts already published in the [repair-capacity audit](../results/experiments/20261217_trame_j1_two_vote_repair_capacity/REPORT.md). It does not read candles, fit a model, open the 2022–2026 reserve, or select a threshold. Dates and predictions do not change.

For 178 down days and 185 up days, the reported 55.711% baseline uniquely rounds from 105 correct down calls and 97 correct up calls. The fixed gate has 23 down and 12 up potential repairs; its potential harms are 12 down and 22 up. A hypothetical selector reaches 60% exactly when

```
5 * (185 * (105 + repairs_down - harms_down)
   + 178 * (97 + repairs_up   - harms_up)) >= 6 * 178 * 185
```

| Repairs retained | Maximum harms that can coexist with 60%, under the most favorable class mix |
|---:|---:|
| 16 | 0 |
| 20 | 4 |
| 25 | 10 |
| 30 | 15 |
| 35 | 20 |

The last row requires all 23 down and 12 up repairs, **zero** down harms and 20 up harms. Even that best mix clears the target by only 0.009 percentage point. At 20 retained repairs, a workable configuration can tolerate four harms at most, versus the 21 harms of the measured updating gate with those 20 repairs. The limiting test is precision and class mix of the changes, not the number of models. A useful next test would fix a causal selection rule on TRAIN and measure all four repair/harm cells independently for each chronological block before touching the reserve.

Reproduce with Python:
```python
for repairs in (16,20,25,30,35):
    wins = [(hd+hu,rd,ru,hd,hu)
            for rd in range(24) for ru in range(13)
            for hd in range(13) for hu in range(23)
            if rd+ru == repairs and
            5*(185*(105+rd-hd)+178*(97+ru-hu)) >= 6*178*185]
    print(repairs,max(wins)[0])
```

## Exact uniform-subset control

A deliberately information-free selector uniformly chooses exactly k of the 69 eligible flips. For each of the four-cell count combinations in the replay above, the number of such subsets is the product of the four binomial coefficients (23 choose repairs_down, 12 choose repairs_up, 12 choose harms_down, 22 choose harms_up). Sum over the count combinations that reach 60%, then divide by (69 choose k). This is an exact static benchmark on the existing mask, not a significance test, a causal score, or an invitation to select k using 2021.

| Activated flips | Subsets reaching 60% | All subsets | Fraction |
|---:|---:|---:|---:|
| 16 | 4059928950 | 1913212193400684 | 0.0002122% |
| 24 | 165366263130660 | 2305629203680278840 | 0.007172% |
| 32 | 8664656202223593 | 47249626017378270486 | 0.01834% |
| 36 | 10624383429813517 | 52976853413424121454 | 0.02005% |
| 40 | 4197236967867636 | 23720460024918645912 | 0.01769% |
| 48 | 15578875364910 | 269807672771096460 | 0.005774% |
| 55 | 231 | 154603005527328 | 1.494e-10% |
| 56 | 0 | 38650751381832 | 0.000% |

Over all 70 activation budgets the maximum is **0.02005% at k=36**. This control treats every candidate date as equally likely to be selected and preserves the exact four outcome classes, but does not model serial dependence. Use a prespecified calendar-block control for comparison with a particular causal route; do not compare this hindsight census with an out-of-sample confidence interval.
