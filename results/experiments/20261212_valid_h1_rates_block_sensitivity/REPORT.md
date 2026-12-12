# VALID — Les taux restent sous CUT quel que soit le mois retiré

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu exact des six scores publiés sur 4 416 heures H1 du second semestre 2021, mêmes six modèles, pas de réajustement ni de nouvelle donnée. Écarts en points de BA face au repère CUT du pilote ; estimations appariées.

| Ajout | Plage après retrait d'un des six mois | Mois positifs / nuls / négatifs | IC 95 % mensuel | IC 95 % hebdomadaire |
|---|---:|---:|---:|---:|
| Nominal | [−0,518 ; −0,303] | 1 / 0 / 5 | [−0,688 ; −0,147] | [−0,903 ; +0,089] |
| TIPS | [−0,603 ; −0,312] | 1 / 0 / 5 | [−0,765 ; −0,070] | [−0,907 ; +0,007] |
| Compensation | [−0,420 ; −0,006] | 3 / 0 / 3 | [−0,892 ; +0,275] | [−0,639 ; +0,080] |
| Proxy SPF | [−0,576 ; −0,420] | 0 / 0 / 6 | [−0,792 ; −0,258] | [−1,008 ; +0,002] |
| Horloge seule | [−0,108 ; +0,001] | 1 / 1 / 4 | [−0,175 ; +0,100] | [−0,224 ; +0,138] |

La faiblesse du score directionnel persiste quel que soit le mois supprimé pour les quatre bras de taux. En revanche, la conclusion **« dégradation dont l'IC exclut zéro » dépend du découpage de blocs** : nominal, TIPS et SPF ne l'établissent plus en hebdomadaire. Six blocs mensuels et des semaines potentiellement corrélées ne suffisent pas à confirmer une baisse générale ; conclusion limitée : pas de gain directionnel démontré sur ce lot. Ce n'est pas une réplication, le même historique est rejoué.

Rejouer avec les [entrées du pilote H1](../20261212_h1_spf_tips_factor/REPORT.md), depuis la racine des entrées gelées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py DOSSIER_XML`. Aucun prix, cas individuel ni accès à la réserve.