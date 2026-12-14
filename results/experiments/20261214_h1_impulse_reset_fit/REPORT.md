# H+1 · La remise à zéro élargit la grammaire, pas la prévision

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats agrégés](metrics.json)

| TRAIN | Test | CUT | Reprise | Net même masque | Dernier même masque | Tous les candidats | Bornes reprise − CUT (quantile 5 %) |
|---|---:|---:|---:|---:|---:|---:|---:|
| long (1059 reprises) | 2020 | 56.819 % | 56.807 % | 56.806 % | 56.794 % | 56.817 % | -0.058 pt |
| long (1059 reprises) | 2021 | 53.813 % | 53.813 % | 53.733 % | 53.802 % | 53.756 % | -0.079 pt |
| near (386 reprises) | 2021 | 53.813 % | 53.757 % | 53.723 % | 53.744 % | 53.779 % | -0.149 pt |

Avec l’ajustement long, 386 puis 406 reprises ne modifient que 9 puis 12 décisions : 4 corrections contre 5 nouvelles erreurs en 2020, puis 6 contre 6 en 2021. L’ajustement court ne change pas le verdict. Sur le même nombre de bascules par mois et direction CUT, au moins 41,50 % des témoins égalent ou dépassent chaque reprise. Le Brier gagne légèrement sur certains témoins, sans résultat directionnel robuste. Même front, dates, budget et règle causale ; aucun seuil retenu.

Le [contrôle de l’origine H+1](../../../research/trame_parallel/gram_h1_origin_timestamp_guard.py) a réussi après récupération du fichier étalon du dépôt : trou et futur rejetés, perturbation du futur sans effet. Les fenêtres réelles utilisent le tampon d’une heure prévu. Réexécuter `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES CUT54.npz`. Aucun prix ou cas unitaire, aucun ordre, réserve fermée.
