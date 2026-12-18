# Gold J+1: external transfer of the signed triplet grammar

This checks whether the BTC triplet idea transfers to a distinct asset. It is an exploratory price-prediction backtest, not a trading simulation. Source: a frozen Dukascopy-derived XAU/USD bid-quote H1 archive; its publisher manifest explicitly does not certify point-in-time delivery, and availability fields are absent. The assumed bar availability at nominal close plus one hour is not independently verified. These are quotes, not trades or official gold settlements.

The fixed target is up versus down-or-flat from 20:00 UTC origin to 20:00 UTC next day, with Monday–Thursday origins only. The model sees only the H1 quotes closed by 19:00 UTC and conditions on at least 12 non-flat bars in its preceding 24-hour window. The filter uses only known features, never the target. Seven ties across all retained origins fall into down-or-flat. A signed cubic of 24 hourly moves is a scale adaptation, not the exact BTC 48-half-hour token. The control permutes the same hourly moves using the same fixed seed as the BTC study.

Train 2011–16: 1,243 origins. Monitor 2017–21: 1,037 origins, 566 up and 471 down-or-flat. Sixteen scheduled origins excluded from both sets by the prior activity rule. Nothing at or after 2022 is used. Frozen ridge-logistic price head and chronological paired weekly bootstrap.

| Model | Balanced accuracy | Paired lift vs price, pp | Repairs / harms |
|--|--:|--:|--:|
| Price reference | 50.485% | 0 | 0 / 0 |
| Normalized net only | 50.750% | +0.265 (-0.550, +1.022) | 10 / 7 |
| Ordered triplets | 50.309% | -0.177 (-1.852, +1.569) | 39 / 41 |
| Permuted triplets | 52.003% | +1.517 (-1.314, +4.433) | 139 / 119 |

The ordered grammar did not outperform the reference or the permutation control. The permutation gain is uncertain and is not promoted. This complements the prior BTC transfer failure; neither transfers the ordering signal convincingly. No confirmed 60%.

Run `python run.py PATH_TO_VERIFIED_H1_ZIP`. Expected SHA-256: `19d5eaeb1a938953021bd010330c5e8bb214e77eca68f2086578f503a8f0f731`. No underlying proprietary prices are copied here; code and aggregated metrics only.
