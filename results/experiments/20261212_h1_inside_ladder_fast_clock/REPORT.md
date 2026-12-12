# H+1 : bougies plus fines et plus récentes, pas de signal pour cette échelle
Sur 35 040 heures communes, mêmes références 2018–21 :

| Largeur de bougie / âge du dernier morceau | Fenêtres avec échelle | BA | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | — | 56,282 % | — |
| 60 min / 60 min | 6 552 | 56,270 % | 63/67 |
| 12 min / 60 min | 5 886 | 56,274 % | 22/25 |
| 12 min / 12 min | 5 770 | 56,274 % | 26/29 |

La bougie horaire reconstruite depuis M1 reproduit le résultat [du pilote](../20261212_h1_inside_ladder_breakout/REPORT.md). Les deux variantes fines laissent le score global à −0,008 point de CUT ; IC mensuel de la version récente [−0,053 ; +0,037]. Elles ont le même score arrondi et non les mêmes comptes d'erreurs. Ni plus frais ni plus fin n'étend le budget de réparations de cette règle (la mémoire raccourcit aussi, de cinq heures à une heure). Pas 60 % atteint, pas de réoptimisation. Horloge vérifiée et 25 perturbations d'une minute postérieure au paquet sans effet par variante.

Rejouer depuis le bac, `OPENBLAS_NUM_THREADS=1 python /chemin/check.py`, [helper de l'échelle](../20261212_h1_inside_ladder_breakout/check.py) renommé `inside_input.py`, et mêmes modules `clock_guard.py`/`order_helper.py`. Les fichiers M1 et les prévisions CUT sont épinglés par empreinte. Première invocation échouée avant calcul (diffusion de la dimension du vecteur temps) ; correction d'indexation sans modifier les variantes. Aucun accès réserve.
