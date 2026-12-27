# Surprise réalisée de prévisions de pairs J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/d158121b31793d96bba18b831a6ebaf4fffd993f/results/experiments/20261227_world_d1_peer_forecast_surprise/PROTOCOL.md), 16 SHA, 64 bras/rejeux (8×4×2), modèles WORD sources gelés, 8 fits sources en plus des décodeurs. Fixture de causalité et vérification des index PASS ; second rejeu à instrumentation de fixture supplémentaire, agrégats strictement identiques. PRETRAIN/Correction/DEV : 170/184/365 et 354/365/731. FULL-COUNT utilise 354/719 TRAIN (contrôle du coût de séparation).

| Cible | TEST | LAST | COUNT | PEER-ERR | PEER-SURP | LAG | JOINT | OWN-SURP | FULL-COUNT |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 | 51.968 | 47.477 | 49.959 | 47.845 | 46.818 | 48.530 | 51.968 |
| ETH | 2019 | 56.510 | 55.374 | 47.299 | 48.611 | 56.548 | 48.574 | 56.510 | 53.396 |
| XRP | 2019 | 58.100 | 58.937 | 59.186 | 55.083 | 55.724 | 56.667 | 58.100 | 56.689 |
| LTC | 2019 | 53.709 | 54.970 | 50.533 | 50.480 | 54.910 | 50.863 | 52.575 | 53.724 |
| BTC | 2020–21 | 57.362 | 51.341 | 50.535 | 51.338 | 45.950 | 47.551 | 46.909 | 59.011 |
| ETH | 2020–21 | 55.271 | 53.173 | 55.271 | 55.174 | 53.652 | 53.378 | 55.271 | 55.506 |
| XRP | 2020–21 | 56.684 | 57.591 | 56.684 | 56.684 | 55.588 | 56.163 | 56.684 | 57.538 |
| LTC | 2020–21 | 53.245 | 50.553 | 50.470 | 51.117 | 52.837 | 48.237 | 51.542 | 51.533 |

## Interprétation

- BTC 2020/21 : **FULL-COUNT 59,011 %** (même score connu, borne +0,725 contre LAST), mais COUNT entraîné seulement sur 2019 tombe à **51,341 %**, soit −7,670 pp par rapport au témoin entraîné 2018–19. Cela montre un effet de fenêtre TRAIN, pas une preuve d'avantage de la quantité seule : l'orientation de 2018 peut modifier les décisions. Le token surprise des pairs 51,338 %, erreur 50,535 %, JOINT47,551 %. Aucun gain face au modèle court, encore moins au long.
- Les états de surprise sont distincts : BTC 2020/21 discordance comptage erreur 129/731, retard 515/731. Le champ n'est pas alias exact de l'erreur mais ne corrige pas utilement la direction. 
- XRP2019 PEER-ERR 59,186 % vs LAST58,100, borne −1,802 pp; COUNT court58,937, borne −2,458 vs LAST, dépasse propre FULL-COUNT sur un lot exploratoire. Aucun transport surprise en 2020/21 (PEER-ERR/SURP exact LAST56,684). ETH2020/21 PEER-SURP55,174 vs LAST55,271, borne−1,417; LTC ne valide pas le champ.
- Le contrôle FULL-COUNT conserve le signal exploratoire connu sur les mêmes dates, pas nouveau score indépendant. Les décodeurs qui exploitent les surprises nécessitent une phase d'entraînement distincte, ce qui réduit les observations disponibles pour leurs correctifs. Il faut distinguer effet de l'information et coût de ce découpage de l'entraînement avant d'attribuer un résultat à la grammaire. Aucun retune, aucune promotion, TWIN non apparié. Données historiques personnelles, réserve 2022–26 fermée.
