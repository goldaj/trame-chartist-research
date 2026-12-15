# J+1 : deux tailles d’arbre ne débloquent pas le signal mèches/corps

Même représentation, mêmes pli et seuils que le [pilote précédent](../20261215_d1_wick_body_coupling/REPORT.md). Arbres de résidus scikit-learn 1.8.0, profondeurs maximales 2 et 4, minimum 64 observations par feuille. Les profondeurs testées obtiennent en pratique 3–4 et 6–7 feuilles. Rejeu du marqueur de minuit et des assertions causales, réserve intacte. Conversion mécanique du nombre de feuilles en entier Python avant écriture JSON, sans modification d'ajustement.

| Correcteur (BA) | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Ridge, commun | 56,929 % | 53,758 % |
| Ridge, couplage réel | 54,862 % | 53,450 % |
| Arbre 2, commun | 52,847 % | 54,733 % |
| Arbre 2, couplage réel | 55,230 % | 54,733 % |
| Arbre 2, témoin décalé | 52,847 % | 54,733 % |
| Arbre 4, commun | 53,018 % | 54,171 % |
| Arbre 4, couplage réel | 51,945 % | 53,677 % |
| Arbre 4, témoin décalé | 52,201 % | 54,171 % |

En 2020 l’arbre 2 réel reprend +2,38 points au contrôle de même taille, intervalle [−0,91 ; +6,04], mais perd toujours −1,42 face à TWIN. En 2021 il rejoint exactement le modèle commun et le témoin (BA, Brier et intervalle d'écart nul), sans démontrer d'apport orienté. L'arbre profond n'améliore pas le tableau. La performance ne justifie ni grille supplémentaire ni validation. Rejeu après le précontrôle UTC : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-mèches/check.py> <pilote-volume-phase/check.py>`. [Protocole](PROTOCOL.md), [métriques](metrics.json).