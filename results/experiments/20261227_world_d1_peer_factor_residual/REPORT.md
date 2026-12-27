# Facteur commun des pairs et résidu propre J+1

Protocole avant fit a518ae64a6200a9e939cec4208a8442fecd0f228. 64 ajustements, 16 SHA, deux replays identiques ; orthogonalité des résidus à leur facteur contrôlée en TRAIN, projections figées. Les prix de la cible ne participent pas au facteur des pairs ; ils entrent dans le résidu. Pas de valeur de poids publiée.

| Cible | Fenêtre | Variance pairs expliquée TRAIN | Facteur PCA/moyenne : signes discordants | Résidu : signes discordants | LAST | COUNT | PCA-JOINT | MEAN-JOINT |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 86,015 % | 0/365 | 3/365 | 51,005 % | 51,968 % | 51,005 % | 51,005 % |
| ETH | 2019–2019 | 84,935 % | 1/365 | 1/365 | 56,510 % | 53,396 % | 54,473 % | 54,757 % |
| XRP | 2019–2019 | 89,408 % | 1/365 | 1/365 | 58,100 % | 56,267 % | 58,077 % | 58,333 % |
| LTC | 2019–2019 | 84,623 % | 0/365 | 2/365 | 53,709 % | 53,086 % | 54,865 % | 54,865 % |
| BTC | 2020–2021 | 85,541 % | 1/731 | 2/731 | 57,362 % | 59,011 % | 52,591 % | 52,441 % |
| ETH | 2020–2021 | 83,195 % | 3/731 | 4/731 | 55,271 % | 55,506 % | 52,491 % | 52,615 % |
| XRP | 2020–2021 | 88,199 % | 0/731 | 2/731 | 56,684 % | 57,029 % | 56,604 % | 56,604 % |
| LTC | 2020–2021 | 84,551 % | 1/731 | 2/731 | 53,245 % | 51,533 % | 53,815 % | 53,686 % |

La première composante explique 83,195–89,408 % de la variance standardisée TRAIN des trois pairs, mais son signe s'écarte de la moyenne standardisée sur seulement 0–3 dates par fenêtre (résidu 1–4). Pour BTC 2020/21, facteur seul reproduit LAST ; PCA-JOINT 52,591 % contre LAST 57,362 %, COUNT 59,011 %, borne −9,027 pp vs COUNT. Le résidu ne fournit pas une amélioration : meilleure séparation géométrique de variance ≠ évidence de direction future. Les écarts PCA/moyenne ne justifient pas de retuner le facteur. Pas de transport ni de gain contre les trois témoins, pas d'interprétation causale économique. TWIN gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
