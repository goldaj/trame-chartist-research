# H1 — La décomposition des taux ne bat pas CUT sur le second semestre 2021

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 4 416 cibles BTC/USD Bitstamp, juillet–décembre 2021, 4 392 couvertes et 24 en repli ; 126 éditions distinctes de rendements en évaluation. 3 737 heures couvertes dans l'ajustement, mais 109 éditions de taux, pondérées à masse égale. La rupture décembre est exclue de l'extension. IC de différence mensuels appariés, **seulement six blocs**, descriptifs.

| Ajout à CUT | BA | Brier | Δ BA vs CUT (IC 95 %), pts | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| Aucun | 54,950 % | 0,247815 | — | — |
| Nominal 10 ans | 54,541 % | 0,247763 | −0,409 [−0,688 ; −0,147] | 39 / 57 |
| TIPS 10 ans | 54,511 % | 0,247827 | −0,438 [−0,765 ; −0,070] | 26 / 45 |
| Compensation de marché | 54,693 % | 0,247645 | −0,257 [−0,892 ; +0,275] | 28 / 40 |
| Nominal moins CPI10 d'enquête | 54,441 % | 0,247817 | −0,509 [−0,792 ; −0,258] | 38 / 60 |
| Horloge seule | 54,907 % | 0,247805 | −0,043 [−0,175 ; +0,100] | 11 / 13 |

Les décisions du nominal et du proxy SPF diffèrent 50 fois. Ni l'enquête ni la compensation ne sont un gain directionnel ; le Brier brut inférieur avec la compensation n'est pas une validation. Rappels : N−R et N−SPF représentent deux objets différents ; aucune des deux constructions ne remplace le TIPS de référence. Source [WORLD](../20261212_world_spf_nominal_tips_decomp/REPORT.md), deux XML 2021 épinglés par le code et publications originales, horloge supposée explicitement (pas de test d'annonce). Rejouer depuis la racine des entrées gelées avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py DOSSIER_XML`. Aucun prix, cas individuel ni accès à la réserve.