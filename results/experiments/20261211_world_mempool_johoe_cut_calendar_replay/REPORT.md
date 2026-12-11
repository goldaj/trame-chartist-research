# Le mempool ne bat pas CUT dans le rejeu de six semaines

Le TRAIN reste strictement le même (280 heures de 2017 et 2018), sans réajuster les paramètres. Les deux semaines originales reproduisent les scores et décisions agrégées du pilote. Les quatre semaines supplémentaires sont ajoutées selon le protocole calendaire, non selon le résultat BTC.

| Bras | 560 nouvelles heures | 840 heures regroupées | Corrections/dégradations regroupées |
|---|---:|---:|---:|
| age | 55,092 % | 56,236 % | 52/61 |
| base | 57,177 % | 57,500 % | 0/0 |
| composition | 55,814 % | 56,212 % | 60/69 |
| delayed | 56,209 % | 56,484 % | 51/58 |
| size | 56,171 % | 56,450 % | 60/67 |

La composition contemporaine perd **1,29 point** face à CUT apparié sur le regroupement, et fait moins bien que la taille seule. Le Brier de tous les bras se dégrade également. La source n’est pas déclarée inutile en général : la conclusion porte sur ces champs, ce décodeur entraîné sur deux semaines et ces six semaines de comparaison. Pas de score officiel ni de conclusion confirmatoire, réserve fermée.

La première version du script s’est arrêtée en construisant le masque du rapport ; `check_v2.py` le rétablit sans modifier ni l’entraînement ni les prévisions. Deux replays identiques et aucun détail par origine publié.
