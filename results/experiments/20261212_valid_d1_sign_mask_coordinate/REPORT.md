# VALID : changer de coordonnées change 114 décisions du filtre
1 826 jours communs. Rotation orthogonale prescrite à l'avance, sans information ni réajustement ajoutés. TWIN intégral conserve toutes ses décisions et ses probabilités à 1e−12. Le masque des signes, lui, change **114 décisions (6,24 %)** : 32/29/10/13/30 sur les cinq plis.

| Variante | BA | Brier brut | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Filtre dans la base originale | 54,327 % | 0,247063 | 152/150 |
| Même filtre dans la base tournée | 54,716 % | 0,247160 | 164/156 |

Gain vs TWIN de la base tournée +0,196 point [−1,597 ; +1,977], non promu. La rotation inverse le verdict ponctuel de BA sans introduire de signal. Ce résultat concrétise le contre-exemple [sur données artificielles](../20261212_gram_coefficient_agreement_basis/REPORT.md). Ne pas rechercher la rotation gagnante sur MONITOR. Une piste motivée doit comparer les prédictions invariantes et leurs erreurs, pas l'identité des coefficients dans une base arbitraire. Aucune réserve ni publication de cas.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, mêmes helpers TWIN/métriques que [l'essai original](../20261212_d1_temporal_coefficient_agreement/REPORT.md).
