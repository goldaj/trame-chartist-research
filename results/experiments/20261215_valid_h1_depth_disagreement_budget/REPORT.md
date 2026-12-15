# VALID · Neuf variantes H+1 n’offrent pas assez de corrections, même à l’oracle

| Minimum de neuf experts qui s'opposent à CUT | Plafond avec réponses 2020 | Plafond avec réponses 2021 |
|---|---:|---:|
| Un seul | 59,345 % | 56,566 % |
| Deux | 58,448 % | 55,617 % |
| Trois | 58,001 % | 55,205 % |
| Cinq | 57,456 % | 54,680 % |

Les neuf signatures sont distinctes mais couvrent seulement 479/493 heures de désaccord, dont 220/241 corrections accessibles. Atteindre 60 % demanderait **126 % / 225 % de la masse de corrections disponible**, même sans nouvelle erreur. Pas de routeur envisageable vers le seuil avec ce seul menu. Son vote majoritaire atteint **56,660 % / 53,949 %** contre CUT local **56,819 % / 53,813 %**. En 2021, 76 réparations et 64 nouvelles erreurs : amélioration locale insuffisante, non reproduite en 2020. Les seuils de consensus sont des diagnostics; aucune optimisation proposée.

[Protocole](PROTOCOL.md) fixé à `3866b9be7bda9fe55c416c12cad7e2b6223bada0`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_h1_volume_budget_carry/check.py ../20261215_h1_volume_budget_training_depth/check.py`. Fixture doublon et vérification vote ≤ oracle passées ; ce plafond concerne ce menu uniquement, pas l’ensemble de TRAME. Réserve fermée.