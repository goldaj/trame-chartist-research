# H+1 · La dispersion des annulations change le token, presque jamais la décision

Le [test GRAM](../20261215_gram_cancel_queue_invariants/REPORT.md) prouvait que les délais moyens FIFO/LIFO coïncident sur un mot soldé, mais pas nécessairement leur dispersion. Sur Binance, le contraste de second moment signé est non nul dans 668 des 797 mots soldés de 2020 et 859 des 960 de 2021. Malgré ça, **il ne change que 11 et 19 décisions par rapport au même modèle sans dispersion**, dont 9 et 17 sur mots soldés. Les deux autres changements par lot viennent de l'ajustement commun des coefficients; le nouveau champ est bien nul hors mots soldés.

| Bras | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Aire + masque (sans dispersion) | 56,721 % | 53,829 % |
| Second moment chronologique | 56,711 % | 53,839 % |
| Second moment permuté | 56,709 % | 53,818 % |

Le vrai ordre n'améliore pas la base en 2020 et ne gagne que +0,011 point par rapport à celle-ci en 2021. Contre CUT : 71 réparations/69 dommages en 2021, écart +0,026 pp et IC par semaines [−0,236 ; +0,307]. Le Brier 2021 est moins bon que celui de la base ajustée. Un contraste structurel distinct n'est donc pas un ingrédient prédictif validé. Ne pas réoptimiser la quantification ou le seuil sur ces lots.

[Protocole](PROTOCOL.md) gelé au commit `a3271160117a255afdd2b31924a4e3ad2235a7f9`. 8 651 origines TRAIN 2019, mêmes fenêtres disponibles pour les variantes, CUT ailleurs. Fixtures : même masse et moyenne, deuxième moment distinct, lacune et mutation à t. Rejeu monothread : `python check.py <archives-BTCUSDT> <CUT> ../20261215_h1_trade_size_regime/check.py`. [Résultats et empreintes](metrics.json), [code](check.py). Réserve fermée.