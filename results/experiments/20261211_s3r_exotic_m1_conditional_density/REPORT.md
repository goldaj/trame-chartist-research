# H1-1303 · Modèle génératif sur tokens minute fixes

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/m1_conditional_density_h1_1303.py). Deux replays identiques sur 43 800 origines, même représentation que [la forêt](../20261211_s3r_exotic_m1_extra_trees_capacity/REPORT.md), 34 667/17 415 origines TRAIN long/court. Les ajustements ont convergé dans leur budget ; aucune intensification des itérations ou allocation GPU. Pas de nouvelle grammaire.

| Modèle | TRAIN court | TRAIN long |
| --- | ---: | ---: |
| Une densité par classe | 55,285 % | 55,335 % |
| Quatre composantes par classe | 55,279 % | 55,244 % |
| CUT | 55,714 % | 55,714 % |

- Quatre composantes TRAIN long : **−0,470 point** sous CUT, IC95 % apparié [−0,705;−0,229] point. Brier 0,246147 contre 0,245642 ; 3 459 décisions changées (7,90 %). Cette famille n'est donc pas limitée à quelques positions, mais la qualité de ses changements ne convient pas ici.
- Rallonger l'historique aide la version à une composante (+0,051 point) et dégrade légèrement la version à quatre (−0,035 point). Plus de capacité n'aide pas sous cette représentation. Aucun candidat promu, réserve fermée.

[Métriques](metrics.json).
