# J+1 · activité des pairs choisissant la grammaire suivante

**La syntaxe change sous l'activité relative des trois autres actifs mais ne gagne pas en direction.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/de19f033ca1460b2440735440195d186a4121f2e/results/experiments/20261228_world_d1_peer_activity_grammar_switch/PROTOCOL.md) · [Correction fixture avant lecture marché](IMPLEMENTATION_NOTE.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA,1 459 fixtures/58 360 vérifications de préfixe, deux exécutions identiques SHA256 82c5f2eb7b23873e2f902f817505568e5ecddc35e225ffc937587fc714185e41. 96 évaluations, 314 TRAIN/365 DEV puis679 TRAIN/731 DEV, garde plus longue que plusieurs essais monde précédents. BTC et autres actifs même support dans chaque comparaison. Aucune réserve.

| Bras BTC | 2019 BA | 2020–21 BA | Δ réponses nettes vs COUNT 2020–21 |
|---|---:|---:|---:|
| LAST | 51,005 | 57,362 | -10 |
| COUNT | 51,968 | 59,011 | 0 |
| MODE | 51,005 | 52,655 | -42 |
| PEER-ACTIVITY | 50,026 | 50,421 | -59 |
| PEER-UNIT | 50,625 | 50,703 | -55 |
| PEER-LAGVOL | 46,553 | 49,873 | -62 |
| PEER-REVERSE | 50,394 | 54,117 | -37 |
| OWN-ACTIVITY | 48,331 | 50,091 | -63 |
| GEOM | 48,845 | 51,785 | -46 |
| FIX4 | 49,277 | 50,296 | -60 |
| CLOCK-LAG | 47,685 | 51,000 | -54 |
| TOKEN-LAG | 51,772 | 53,544 | -40 |

BTC 2020/21 : PEER-ACTIVITY distinct de UNIT 361/731, de LAGVOL 352, de REVERSE 422, calendrier à mêmes durées 513. Le mode AREA est actif 515/731. PEER-ACTIVITY 50,421 % contre COUNT 59,011 %, −59 réponses nettes, borne -11,402 pp. Le volume renversé donne 54,117 % mais reste sous les références. Tous les contrôles ne sont pas indépendants : les parseurs récursifs divergent après une première commutation, sans autant de nouveaux événements.

| Actif / fenêtre | LAST | COUNT | PEER-ACTIVITY | Δ net vs COUNT |
|---|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,968 | 50,026 | -6 |
| BTC 2020–21 | 57,362 | 59,011 | 50,421 | -59 |
| ETH 2019 | 56,510 | 54,335 | 50,670 | -14 |
| ETH 2020–21 | 55,271 | 55,506 | 51,665 | -26 |
| XRP 2019 | 58,100 | 56,689 | 51,893 | -19 |
| XRP 2020–21 | 56,684 | 57,538 | 51,328 | -42 |
| LTC 2019 | 53,709 | 53,086 | 49,167 | -15 |
| LTC 2020–21 | 53,245 | 51,533 | 51,010 | 0 |

LTC 2020/21 : le témoin géométrique simple atteint 55,341 % (+37 nettes et borne +0,794 pp contre COUNT) mais sa borne vs LAST est négative. Aucun gain transporté attribuable à l'activité fraîche, aucune promotion. Ni volume relatif signé ni vote ne décrivent le sens de l'initiateur d'une transaction. Ne pas retuner les poids et seuils après observation.
