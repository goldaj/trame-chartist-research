# H1-254 ECHOCHAMBER — mémoire du mouvement le plus proche

[Protocole](../../../research/s3r_exotic/PROTOCOL_254_ECHOCHAMBER.md) · [Code](../../../research/s3r_exotic/echochamber_h1_254.py) · [Métriques](metrics.json)

Huit champs comparent les signes des quatre derniers mouvements au signe et au successeur terminé de l'ancien mouvement d'amplitude la plus proche. Sur 43 800 origines Bitstamp H1 2017–21, 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Écho proche | 55,622 % | 0,245677 | 1 032 |
| Successeurs décalés | 55,674 % | 0,245693 | 1 043 |
| Amplitude la plus éloignée | 55,507 % | 0,245717 | 1 009 |

Écart −0,092 point contre CUT, intervalle apparié mensuel 95 % [−0,261 ; +0,077] point et 20 mois gagnés sur 59. Le témoin à successeurs décalés se classe devant ; ni gain directionnel ni Brier. L'écho modifie 2,36 % du poids équilibré et ne pourrait pas rejoindre 60 % par ces changements seuls, même en corrigeant sans erreur. Pas d'élargissement.

Fixture proche et miroir, successeurs désalignés, futur sans effet, échelle inchangée, lacune rejetée. Deux passes exactes pour métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec le cache épinglé, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.echochamber_h1_254 --out exotic254`.
