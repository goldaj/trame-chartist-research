# H+1 : neutraliser les petits mouvements SOFR donne deux corrections nettes
H2 2019, 4 416 heures admissibles/126 éditions, TRAIN 3 551 heures/100 éditions à poids égaux. Métrique : précision équilibrée.

| Variante | H2 | H2 sans septembre | Corrections / dégradations H2 |
|---|---:|---:|---:|
| CUT | 57,684 % | 58,249 % | — |
| Taux médian | 56,770 % | 57,318 % | 305/340 |
| Queue p99−médiane | 57,711 % | 58,357 % | 14/13 |
| IQR brut | 57,706 % | 58,222 % | 3/2 |
| IQR retardé cinq éditions | 57,729 % | 58,195 % | 15/13 |
| IQR, neutralisation de variation incertaine | 57,730 % | 58,303 % | 4/2 |
| Âge/calendrier | 57,498 % | 58,033 % | 15/23 |

La neutralisation sous bande hypothétique laisse 432 heures avec signe de changement certain (14 éditions) contre 2 688 heures avec variation brute ; elle conserve le niveau dans tous les cas admissibles. Delta vs CUT : +0,046 point, IC mensuel descriptif **[+0,002 ; +0,094]**, six blocs, six décisions changées. La borne n'est pas corrigée pour la comparaison de variantes. Le témoin retardé a quasiment le même point brut (+0,045) et autant de corrections nettes. Conclusion : ni attribution robuste à la fraîcheur, ni nouveau meilleur modèle, ni 60 %. Ne pas sélectionner le cas d'arrondi ; une confirmation exigerait un autre lot gelé.

Archives et [garde conservatrice SOFR 2019](../20261212_world_sofr_calendar_2019/REPORT.md), sans prétendre au premier tirage. Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py SOFR.json`, même helper `calendar_input.py` que [J+1](../20261212_d1_sofr_2019_dispersion/REPORT.md) et [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py). Aucun cours ni prévision unitaire publiée, réserve fermée.
