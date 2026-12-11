# H1-1302 · Autre type de modèle sur les tokens minute fixes

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/m1_extra_trees_capacity_h1_1302.py). Deux replays identiques sur 43 800 origines, même représentation que [H1-1287](../20261211_s3r_exotic_m1_nystrom_landmarks/REPORT.md), 34 667/17 415 origines TRAIN long/court. Même profondeur 6 et minimum 40 par feuille : seul le nombre d'arbres et l'historique changent par axe. Pas de nouvelle grammaire.

| Modèle | TRAIN court | TRAIN long |
| --- | ---: | ---: |
| 64 arbres | 55,629 % | 55,663 % |
| 192 arbres | 55,643 % | 55,688 % |
| CUT | 55,714 % | 55,714 % |

- À 192 arbres, l'historique plus long améliore la précision brute de 0,045 point ; à TRAIN long, 192 plutôt que 64 ajoute 0,025 point. La forêt 192/long devance la tête linéaire au même token (55,631 %) mais demeure **−0,027 point** sous CUT, IC95 % apparié [−0,157;+0,099] point. Brier 0,245653 contre 0,245642 ; 990 décisions changées (2,26 %).
- Cette nouvelle **famille de modèles** ne confirme pas de gain ni une amélioration par davantage de temps d'entraînement à modèle fixe. Aucun candidat promu, réserve fermée.

[Métriques](metrics.json).
