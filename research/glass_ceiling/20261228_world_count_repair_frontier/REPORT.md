# Frontière exacte de réparation contre COUNT monde

**Sept corrections certaines suffiraient à franchir 60 % en valeur ponctuelle sur BTC 2020–21 ; ce n'est pas une validation.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/4df0603a06ec790d010a58dddb9ca817c33cbdb1/research/glass_ceiling/20261228_world_count_repair_frontier/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json), [source figée](https://github.com/goldaj/trame-chartist-research/blob/9bc985efd03722bc49398f3fdb353de7e63af3cb/results/experiments/20261228_world_d1_prequential_count_repair/metrics.json). 1 323 fixtures, 16 frontières calculées (4 actifs, deux périodes, fixe/online), deux replays identiques. Aucun fit ni données individuelles.

| Lot | COUNT BA | Bascules possibles | Réparations / dommages | Minimum de réparations sans dommage pour 60 % | Précision minimale optimiste |
|---|---:|---:|---:|---:|---:|
| BTC 2019 FIX | 51,968 | 72 | 38 / 34 | 30 | 82,609 % |
| BTC 2019 ONLINE | 50,855 | 74 | 39 / 35 | 34 | 88,636 % |
| BTC 2020 FIX–21 | 59,011 | 165 | 78 / 87 | 7 | 51,429 % |
| BTC 2020 ONLINE–21 | 58,637 | 162 | 76 / 86 | 10 | 52,778 % |
| ETH 2019 FIX | 53,396 | 83 | 39 / 44 | 24 | 72,222 % |
| ETH 2019 ONLINE | 53,914 | 74 | 34 / 40 | 22 | 73,913 % |
| ETH 2020 FIX–21 | 55,506 | 143 | 71 / 72 | 30 | 62,281 % |
| ETH 2020 ONLINE–21 | 57,316 | 146 | 66 / 80 | 18 | 56,410 % |
| XRP 2019 FIX | 56,689 | 84 | 43 / 41 | 12 | 57,333 % |
| XRP 2019 ONLINE | 56,501 | 79 | 40 / 39 | 12 | 57,971 % |
| XRP 2020 FIX–21 | 57,029 | 185 | 73 / 112 | 21 | 57,937 % |
| XRP 2020 ONLINE–21 | 56,502 | 185 | 74 / 111 | 25 | 59,677 % |
| LTC 2019 FIX | 54,332 | 87 | 37 / 50 | 21 | 69,811 % |
| LTC 2019 ONLINE | 52,177 | 89 | 39 / 50 | 29 | 79,592 % |
| LTC 2020 FIX–21 | 51,533 | 179 | 87 / 92 | 62 | 77,679 % |
| LTC 2020 ONLINE–21 | 52,418 | 172 | 85 / 87 | 55 | 73,913 % |

BTC COUNT-FIX 2020/21 59,011 %, 165 occasions dont 78R et87H. Pour 20 sélections, il faut au moins 13 bonnes (65 %) favorablement réparties ; à 50 au moins 27 (54 %), à 100 au moins 52 (52 %). Sans sélection fondée sur une information pertinente, le pool global ne donne que 47,27 % de réparations, et une sélection uniforme a une espérance négative. GATE-TYPE-FIX faisait 19R sur48 (26 nécessaires), GATE-JOINT-FIX 35R sur83 (43 nécessaires). Par rapport à COUNT-ONLINE, le minimum sans dommage est 10 et JOINT-ONLINE 35R/73 (40 nécessaires). La distinction de base est essentielle pour ne pas additionner des réparations incompatibles.

Sur BTC 2019, le référentiel fixe ne vaut que 51,968 % : il faudrait 30 réparations parfaites sur 38 disponibles et au minimum 82,609 % de précision. La proximité de 60 % n'est donc pas stable chronologiquement. Les autres actifs nécessitent 12 à 62 réparations parfaites selon la période et la base. Cette frontière représente une possibilité optimiste avec réponses connues, pas une règle de décision. En particulier, 7 bonnes corrections ne garantissent pas une borne statistique indépendante ≥60 %. Conserver les fenêtres DEV et la réserve fermée, sans ajuster une règle sur cette frontière.
