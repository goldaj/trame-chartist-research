# H1-1266 · Augmenter la taille et la durée du boosting sur les mêmes tokens

[Protocole avant ajustement](PROTOCOL.md), deux relectures aux mesures identiques en 28,7 s et 32,1 s murales, un fil CPU, scikit-learn 1.8.0. 34 667 origines TRAIN et 43 800 origines MONITOR communes, mêmes 11 champs de départ. Aucune réserve ni sélection post-hoc.

| Feuilles max | 20 arbres | 80 arbres |
|---|---:|---:|
| 4 | 55,623 % | 55,659 % |
| 16 | 55,562 % | 55,526 % |

Le modèle grand et long, fixé avant test, est à 55,526 % contre CUT 55,714 % (−0,188 pp, IC apparié mensuel [−0,367 ; −0,008] pp, avant correction globale d’exploration) et linéaire 55,631 % (−0,105 pp, IC [−0,295 ; +0,079] pp). Prolonger l’entraînement aide légèrement le petit modèle à l’intérieur de cette grille, pas le grand ; il ne dépasse pas CUT et ne prouve aucun effet général. L'expérience change le décodeur seulement ; pas une nouvelle grammaire. Le test H1-1254 sur les interactions quadratiques reste distinct. [Code](../../../research/token_grammar/m1_hidden_area_boosting_h1_1266.py) · [Mesures](metrics.json).