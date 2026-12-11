# D1-1202 · Forêt aléatoire à taille contrôlée

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/h1_extra_trees_capacity_d1_1202.py). Port [H1-1302](../20261211_s3r_exotic_m1_extra_trees_capacity/REPORT.md), ici des fenêtres H1 de 24 heures par jour, sans M1 ajouté. Précontrôle UTC, deux replays identiques et 1 826 origines ; TRAIN 1 436 long et 706 court.

| Modèle | TRAIN court | TRAIN long |
| --- | ---: | ---: |
| 64 arbres | 52,275 % | 52,020 % |
| 192 arbres | 52,037 % | 52,054 % |
| TWIN | 54,521 % | 54,521 % |

- La forêt longue 192 arbres fait **−2,466 points** vs TWIN, IC95 % apparié [−3,844;−1,039] points, Brier 0,248284 contre 0,247736. 274 décisions changées. La même forme décodée linéairement fait mieux (52,538 %) tout en restant sous la référence.
- Les effets de la taille et de l'historique ne vont pas systématiquement dans le même sens. Pas de nouvelle grammaire, pas de promotion et réserve fermée.

[Métriques](metrics.json).
