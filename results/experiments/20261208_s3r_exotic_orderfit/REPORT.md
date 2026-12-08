# H1-534 ORDERFIT

[ORDERGRID](../20261208_s3r_exotic_ordergrid/REPORT.md) établissait l'identifiabilité d'un ordre, sans test de prédiction. Ici, sur 41 766 origines ajustables, 3 814 ont un ordre récupéré. Le témoin à âge apparié donne le côté opposé sur 1 933 de ces origines (50,68 %). Ajouter le signe change 63 décisions dans le masque et 34 en dehors (variation indirecte des coefficients communs).

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Premier côté par extrema | 55,659 % | 0,245617 |
| Côté par clôtures minute | 55,657 % | 0,245620 |
| Côté d'une occurrence passée de même âge | 55,609 % | 0,245614 |
| Masque et âge sans côté | 55,656 % | 0,245619 |
| Marges sans information minute | 55,652 % | 0,245618 |
| CUT | 55,714 % | 0,245642 |

Écart réel−CUT −0,055 point, IC95 apparié par mois [−0,177 ; +0,070]. Réel−masque +0,003 [−0,034 ; +0,040] ; réel−clôtures +0,002 [−0,032 ; +0,038]. La précision de la description minute ne se traduit pas par un gain directionnel avec cette lecture et une heure de garde. Ne pas traiter les deux propriétés comme équivalentes.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/orderfit_h1.py). Plis mensuels, seuil et repli CUT conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/orderfit_h1.py exotic534/a` après génération des tokens privés par ORDERGRID ; répéter avec `exotic534/b`.
