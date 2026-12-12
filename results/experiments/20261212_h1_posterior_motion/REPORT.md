# H+1 : la trajectoire de CUT corrige trois erreurs nettes, pas une amélioration établie
35 040 heures 2018–21, 34 900 admissibles avec continuité UTC et prior identique ; 140 en repli. Aucun prix nouveau, seules les prévisions CUT épinglées au plus tard à l'origine.

| Variante | BA | Corrections / dégradations |
|---|---:|---:|
| CUT | 56,282 % | — |
| Niveau + écart à médiane récente | 56,291 % | 40/37 |
| Niveau + rang absolu du niveau | 56,318 % | 117/108 |
| Écart aux deux anciens | 56,291 % | 44/41 |
| Écart retardé 24 h | 56,197 % | 81/111 |

Primaire +0,009 point, IC mensuel apparié [−0,032 ; +0,054]. Même BA au millième avec le témoin ancien ; le classement de niveau atteint un meilleur point brut, mais l'IC [−0,069 ; +0,139] couvre zéro et son Brier brut est inférieur au candidat, supérieur à CUT. Le témoin décalé ne constitue pas un contrôle positif. Ne pas promouvoir le classement ni optimiser la fenêtre. Sens exact « repère en mouvement », non une accélération financière. 25 perturbations de prévision postérieure, aucun effet. Aucune réserve ni publication par heure.

Reproduction : `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, avec [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) sur PYTHONPATH. Archive CUT épinglée ; détails dans le prévol.
