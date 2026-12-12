# VALID — L'écart d'ordre observable persiste à amplitude appariée

[Protocole](PROTOCOL.md) 2fb935a. `python check.py`, mêmes SHA et filtres que [l'audit de couverture](../20261212_valid_ohlc_extreme_order_coverage/REPORT.md). Pourcentage de minutes non plates, à volume positif, où l'ouverture détermine le premier extrême. La dernière colonne réapplique à chaque année les proportions de classes de 2021 ; pas d'imputation.

| Novembre | ≤1 pb | >1–3 pb | >3–10 pb | >10 pb | Observé | Standardisé sur 2021 |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 76,29 % | 59,37 % | 55,10 % | 46,37 % | 53,70 % | 51,55 % |
| 2018 | 44,52 % | 32,97 % | 23,50 % | 12,95 % | 20,35 % | 19,39 % |
| 2019 | 25,10 % | 14,68 % | 10,79 % | 10,71 % | 11,15 % | 10,98 % |
| 2020 | 47,26 % | 23,73 % | 19,01 % | 16,21 % | 17,78 % | 18,10 % |
| 2021 | 34,84 % | 17,14 % | 13,14 % | 11,84 % | 12,83 % | 12,83 % |

L'écart 2017–2021 ne descend que de **40,87 à 38,72 points** avec ces quatre bandes d'amplitude. Le masque peut donc représenter un changement d'époque plutôt qu'un motif transférable, sans que ce contrôle identifie la cause (liquidité, précision, conventions d'archive ou autres variables). Certaines petites cellules, p. ex. ≤1 pb en 2021, n'ont que 155 minutes. Comparer un modèle qui voit le masque seul et un témoin qui voit la position dans la bougie, sur les mêmes dates. Aucun score BTC, réserve fermée.
