# H+1 : l'IQR brut gagne un peu en 2020, la version filtrée ne se réplique pas
8 760 heures de la cohorte CUT 2020, 8 447 couvertes (243 éditions), 313 replis. Modèle SOFR entraîné sur le début de 2019, aucun ajustement sur 2020. Toutes les valeurs de BA sont appariées.

| Variante | BA 2020 | S1 | S2 | Corrections / dégradations |
|---|---:|---:|---:|---:|
| CUT | 56,830 % | 56,220 % | 57,460 % | — |
| IQR neutralisé, candidat | 56,824 % | 56,199 % | 57,469 % | 6/7 |
| IQR brut, secondaire | 57,002 % | 56,362 % | 57,663 % | 23/9 |
| IQR retardé cinq éditions | 56,819 % | 56,255 % | 57,402 % | 35/34 |
| Queue | 56,907 % | 56,246 % | 57,590 % | 15/9 |
| Taux médian | 50,655 % | 51,346 % | 50,180 % | 1 517/2 172 |
| Âge/calendrier | 56,829 % | 56,222 % | 57,460 % | 27/28 |

Primaire : −0,007 point, IC mensuel descriptif 95 % [−0,065 ; +0,051]. **Secondaire IQR brut** : +0,171 point [ +0,031 ; +0,316 ], 14 corrections nettes ; les deux semestres sont légèrement meilleurs en point brut, mais Brier global un peu pire. Le témoin retardé est quasi neutre ; les bornes ne corrigent pas la multiplicité, 32 décisions du bras brut seulement. Garder comme piste à auditer sur répétitions d'édition et autres dates gelées, ne pas promouvoir. À l'opposé, la médiane dépasse trois unités de son échelle TRAIN sur au moins une dimension pour 8 447/8 447 heures ; aucune saturation 0/1 ici, mais échec directionnel net.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py SOFR_2019.json SOFR_2020.json` depuis le bac ; [calendriers](../20261212_d1_sofr_2020_frozen_transfer/REPORT.md) et [métriques](../20261212_d1_signed_order_inversion/order_helper.py) identiques. Aucun accès à la réserve 2022–26.


Périmètre calendaire : la cohorte CUT 2020 [exclut 24 heures par sa garde](../20261212_valid_cut_utc_cohort_reconciliation/REPORT.md), sans incidence sur l'appariement ou les scores de ce rapport.
