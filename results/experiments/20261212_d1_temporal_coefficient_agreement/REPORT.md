# J+1 : filtrer les coefficients sur leur stabilité ne bat pas TWIN
1 826 dates communes 2017–21 ; seuls les sous-ensembles du TRAIN antérieur de chaque pli servent au filtre, aucun seuil ajusté.

| Modèle | BA | Brier brut | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Masque par deux moitiés temporelles | 54,327 % | 0,247063 | 152/150 |
| Moyenne des deux modèles | 53,664 % | 0,247753 | 23/39 |
| Masque à semaines alternées | 52,919 % | 0,247967 | 70/99 |

Durée temporelle : 5, 5, 9, 9, 8 coefficients conservés sur 14 par pli ; alternance : 9, 11, 10, 11, 9. La BA peut baisser malgré deux corrections nettes brutes, car les classes n'ont pas la même taille. Delta du filtre temporel −0,194 point (IC apparié mensuel [−2,042 ; +1,692]). Le Brier inférieur ne qualifie pas le filtre en direction. Les signes de coefficients, sensibles aux dépendances entre colonnes, ne sont pas un test de causalité. Aucun filtre retenu, aucune réserve consultée.

Rejouer depuis le bac, `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` ; mêmes [helper TWIN et métriques](../20261212_d1_signed_order_inversion/REPORT.md). Précontrôle UTC local passé avant exécution.
