# GRAM · Un retour peut exiger à la fois un mouvement du prix et une révision d’ancre

18 750 couples chemin/calendrier par largeur. Parmi les retours au pas de révision, on garde l’autre variable immobile pour évaluer chaque changement seul, à armement et historique passés identiques.

| Suffisance au pas de révision | Bande ponctuelle | Bande ±1 |
|---|---:|---:|
| Le prix seul, pas l’ancre | 0 | 1 000 |
| L’ancre seule, pas le prix | 198 | 500 |
| Chacun seul suffit | 0 | 1 000 |
| Les deux sont nécessaires | 1 198 | 500 |
| Total | 1 396 | 3 000 |

Avec des bandes disjointes, l’ancien référentiel interdit un événement au point de la nouvelle ancre, par construction. Toutefois **85,8 %** des retours coïncidant avec cette mise à jour exigent aussi le mouvement du prix. Classer tous ces cas « ancre seule » serait incorrect. Le recouvrement rend les quatre cas possibles ; masquer indistinctement tous les retours à la révision peut également effacer des retours qu’on aurait vus sans changer l’ancre. Les 187 500 contrôles de préfixe et les fixtures passent. Aucun marché, aucune inférence économique ; rejouer `python check.py`.
