# Graphe de synchronie multi-actifs J+1

Protocole avant fit fd87ce36e5d1d1983c18efa457045e6c5e6ae15e. 64 ajustements, 16 SHA, deux replays identiques, 64 graphes synthétiques et invariance au renversement du temps des fenêtres. Arête si ≥6/8 signes accordés. Taille composante et degré ne sont pas identiques quand la connexion est indirecte. 356/721 origines TRAIN selon fenêtre, mêmes dates de test pour tous les bras.

| Cible | Fenêtre | N | Graphe vs rotation (tokens) | Connexion indirecte | LAST | COUNT | GRAPH-JOINT | ROTATED | AGREEMENT-BIN |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 365 | 342 | 105 | 51,005 % | 51,968 % | 52,750 % | 51,038 % | 51,205 % |
| ETH | 2019–2019 | 365 | 362 | 78 | 56,510 % | 53,396 % | 56,139 % | 55,716 % | 56,491 % |
| XRP | 2019–2019 | 365 | 358 | 106 | 58,100 % | 56,689 % | 56,908 % | 55,483 % | 58,062 % |
| LTC | 2019–2019 | 365 | 331 | 87 | 53,709 % | 53,724 % | 54,587 % | 51,104 % | 53,709 % |
| BTC | 2020–2021 | 731 | 705 | 263 | 57,362 % | 59,011 % | 55,033 % | 56,908 % | 57,638 % |
| ETH | 2020–2021 | 731 | 698 | 150 | 55,271 % | 55,506 % | 56,431 % | 53,197 % | 56,846 % |
| XRP | 2020–2021 | 731 | 686 | 221 | 56,684 % | 57,538 % | 55,690 % | 56,684 % | 56,647 % |
| LTC | 2020–2021 | 731 | 710 | 213 | 53,245 % | 51,533 % | 52,300 % | 52,971 % | 53,375 % |

BTC 2020/21 : 705/731 états joints différents du placebo rotaté, 263 connexions indirectes. GRAPH-JOINT 55,033 % contre COUNT 59,011 %, borne −7,197 pp ; ROTATED 56,908 %, donc pas de gain de la structure. ETH AGREEMENT-BIN 56,846 %, borne +0,298 vs LAST, −0,027 vs COUNT, ne se transporte pas en 2019. Aucun résultat principal ne bat robustement les trois témoins ni ne transporte. La composante connexe encode la transitivité de l'accord de signes, pas la causalité des actifs. Aucun score confirmé à 60 %, TWIN gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
