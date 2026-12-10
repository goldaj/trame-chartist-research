# D1-863 · PHASECANCEL : annuler une pulsation sans en annuler une autre

On coupe lorsqu’un rythme à trois temps s’annule exactement (trois sommes égales) alors que les deux temps pairs et impairs gardent des signes opposés. Les suites +++--- et ++--+- partagent les mêmes nombres de signes et les mêmes extrémités, mais seule la première satisfait la règle à six lettres. Ce test porte sur les signes quantifiés et leur placement, pas sur une mesure spectrale de prix bruts.

Sur **1 826 dates** 2017–21, **155 fermetures (8,49 %)** ; durée moyenne 14,4 h dans le jour clos. 96 fermetures TRAIN long, 50 court.

| Variante | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| PHASECANCEL, TRAIN long | 54,029 % |
| PHASECANCEL, TRAIN court | 54,258 % |
| Même fermeture, durée seule | 54,156 % |
| Annulation de période trois seule | 54,055 % |
| Opposition pair/impair seule | 53,741 % |
| Fenêtre de 24 h | 54,105 % |

Le long change 31 décisions : Δ −0,492 point, IC mensuel apparié [−1,072 ; +0,102]. Brier 0,247919 contre 0,247736. La combinaison des deux phases ne bat ni la durée seule ni TWIN et ne justifie pas de retoucher les seuils sur ce lot.

[Protocole avant fit](PROTOCOL.md) · [Code](../../../research/token_grammar/phasecancel_d1_863.py) · [Agrégats](metrics.json). Deux lectures identiques, réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/phasecancel_d1_863.py out/phasecancel`.
