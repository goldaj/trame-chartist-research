# VALID — chercher un meilleur tri ou chercher un nouveau vote, ce n'est pas le même travail

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Plafonds initiaux](../20261213_valid_fixed_margin_budget/REPORT.md)

**25 391 origines OOF avant 2017**, CUT local **57,580 %**, manque de **2,420 points**. Une correction de la classe de taille N vaut 1/(2N) de précision équilibrée. Les poids sont calculés dans la classe vraie, pas par simple nombre de paris réussis.

Pour la porte **RANGS fort**, qui a 1 098 réparations possibles mais 1 315 dégradations possibles :

| Part pondérée des dégradations que le tri laisse passer | Part pondérée des corrections à retenir pour atteindre 60 % |
|---|---:|
| 0 % | 55,96 % |
| 10 % | 67,93 % |
| 25 % | 85,89 % |
| 50 % | impossible (115,82 %) |

Même en conservant toutes les réparations, le tri doit écarter au moins **63,22 %** du poids des dégradations. Ce sont des conditions nécessaires sur les décisions rétrospectives, pas un score prédictif.

Pour **CUT faible**, il manque au minimum **29** nouveaux bons votes sur les dates de cette porte où CUT et RANGS sont d'accord, même si les désaccords existants sont triés parfaitement et si ces nouveaux votes ne nuisent nulle part. Pour **l'intersection**, la borne est de **283** dans la porte : en pondérant toutes les additions comme la classe la plus lourde on obtiendrait 282, mais seules 215 erreurs de cette classe sont disponibles. Un correcteur qui contredit deux modèles d'accord produit un **nouveau vote** ; ce n'est plus un meilleur tri du menu existant.

Priorité pratique : établir que la nouvelle source fournit des corrections *hors menu* avant d'ajouter un routeur à ces deux portes. Pour RANGS fort, ne tester un tri que sur un discriminant connu avant le résultat et geler des objectifs séparés de préservation et de nuisance. Aucune extrapolation à CUT 2017–21, deux replays de l'arithmétique exacte, réserve fermée.