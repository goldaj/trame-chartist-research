# VALID : un arbre indépendant ouvre le menu H+1 au-delà de 70 %, seulement en oracle

| Lot, TRAIN long | Ancien plafond | Avec canal position seule | Nouvelles réparations accessibles | Gain idéal | Placebo (P5 / médiane / P95) |
|---|---:|---:|---:|---:|---:|
| 2020 (8 760 h) | 58,358 % | 74,086 % | 1 337 | +15,728 pts | +15,590 / +15,846 / +16,100 pts |
| 2021 (8 759 h) | 55,248 % | 72,267 % | 1 472 | +17,019 pts | +16,385 / +16,683 / +16,972 pts |

En 2021, le gain de couverture dépasse de **0,047 point** le 95e percentile du témoin qui conserve le mois, la direction CUT, la marge, la couverture et l’activation antérieure. Il est sous la médiane en 2020 : pas de transfert. La majeure partie du plafond supplémentaire s’explique par la fréquence et la localisation des changements proposés. L’oracle connaît l’issue à chaque décision, contrairement au modèle.

Si l’on n’active l’arbre que hors du premier quintile de marge, sans lire les réponses, il fait **52,278 %** contre **56,819 %** CUT en 2020 et **52,715 %** contre **53,813 %** en 2021 (1 155 réparations / 1 283 dégâts cette dernière année). Un expert indépendant élargit l’espace de choix, et ne suffit pas à choisir correctement. Pas de nouveau fit, réserve fermée. Rejouer avec les trois scripts du [menu précédent](../20261214_valid_h1_orthogonal_recent_menu/REPORT.md), puis [le script du canal](../20261214_h1_extreme_age_independent/check.py), enfin les deux mêmes sources Kraken/CUT. 4 096 permutations seed 16.