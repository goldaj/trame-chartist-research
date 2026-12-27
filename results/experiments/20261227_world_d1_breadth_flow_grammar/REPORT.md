# Flux de largeur du marché · Net et rotations compensées

64 ajustements/rejeux, parité métrique exacte des témoins LAST/COUNT, quatre cibles BTC/ETH/XRP/LTC, 361/365 et 726/731, 16 SHA déjà qualifiés, pas de téléchargement, réserve fermée. 64 fixtures exhaustives : U−D=variation du compte de pairs haussiers, U+D=nombre de changements ; dix états possibles de (U,D) et donc de (delta,churn) sur trois pairs. Le protocole emploie alphabet nominal (28 états delta/churn) ; 10 occupés dans chacun des huit couples, cellules impossibles explicites, pas de correction choisie après résultats.

| Cible | TEST | LAST | COUNT | COUNT-LAG | DELTA | CHURN | BOTH | COUNT-DELTA | FLOW-LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 % | 51.968 % | 51.289 % | 53.781 % | 52.332 % | 54.263 % | 53.065 % | 53.797 % |
| ETH | 2019 | 56.510 % | 53.396 % | 55.229 % | 52.376 % | 57.687 % | 52.758 % | 51.632 % | 52.963 % |
| XRP | 2019 | 58.100 % | 56.267 % | 58.718 % | 58.288 % | 56.584 % | 58.190 % | 57.549 % | 54.035 % |
| LTC | 2019 | 53.709 % | 53.086 % | 51.134 % | 51.892 % | 49.722 % | 51.539 % | 54.520 % | 54.550 % |
| BTC | 2020–2021 | 57.362 % | 59.011 % | 54.690 % | 52.527 % | 52.318 % | 53.130 % | 52.539 % | 54.996 % |
| ETH | 2020–2021 | 55.271 % | 55.506 % | 53.722 % | 55.256 % | 52.660 % | 54.635 % | 57.468 % | 51.733 % |
| XRP | 2020–2021 | 56.684 % | 57.029 % | 54.203 % | 51.467 % | 55.526 % | 51.401 % | 50.611 % | 51.216 % |
| LTC | 2020–2021 | 53.245 % | 51.533 % | 53.669 % | 52.795 % | 52.672 % | 52.558 % | 53.505 % | 49.943 % |

- BTC compte inchangé malgré rotation des signes : 11/365 en 2019, 14/731 en 2020/21. Nouveau token structurellement distinct, mais événements peu fréquents. Récent DELTA 52,527 %, CHURN 52,318 %, BOTH 53,130 %, COUNT-DELTA 52,539 % contre LAST 57,362 % et COUNT 59,011 %. Flux retardé 54,996 %. Tous les nouveaux bras perdent face à COUNT ; l'ajout d'une variable de flux ne résout pas la rareté des cellules directionnelles.
- ETH 2020/21 COUNT-DELTA 57,468 %, borne +0,132 pp vs LAST, borne −0,076 pp vs COUNT. 2019 ce bras 51,632 % vs LAST 56,510 %. ETH CHURN 2019 57,687 %, dépasse COUNT mais pas LAST avec borne positive. XRP/LTC aucun gain transporté.
- La grammaire du compte simple reste le témoin exploratoire BTC, non confirmé sur une fenêtre indépendante. La combinatoire explicite évite de confondre nombre de changements, flux net et rotation silencieuse, mais davantage de contexte n'implique pas meilleure direction. Aucune promotion ni retune. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
