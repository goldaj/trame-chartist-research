# Horloges entrelacées écart/corps des pairs — monde J+1

Protocole avant calcul [502e87ba](https://github.com/goldaj/trame-chartist-research/blob/502e87bafd22e73806d6bc987714ff88a103af3f/results/experiments/20261228_world_d1_peer_gap_body_interleaved_clocks/PROTOCOL.md). 80 évaluations, 39 366 fixtures modes et 157 464 contrôles préfixe/réflexion, 16 archives natives SHA conformes, aucun téléchargement. TRAIN 330/695 jours, DEV 365/731, mêmes origines chez quatre cibles. Tous les contrôles exécutés sur CPU ; pas d'usage de la réserve.

| Cible (2020–21) | LAST | COUNT | ASYNC | FIX4 | GAP-CLOCK | BODY-CLOCK | FRESH |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57.362 % | 59.011 % | 50.713 % | 51.706 % | 49.459 % | 53.427 % | 54.141 % |
| ETH | 55.271 % | 55.506 % | 52.758 % | 49.634 % | 53.627 % | 52.480 % | 54.883 % |
| XRP | 56.684 % | 57.029 % | 54.791 % | 53.796 % | 52.536 % | 52.780 % | 54.266 % |
| LTC | 53.245 % | 51.533 % | 51.972 % | 49.820 % | 48.500 % | 49.394 % | 52.141 % |

BTC : 414 clôtures d'écart et 412 de corps chez trois pairs ; les deux groupes clos le même jour sur 146 origines. ASYNC change de token par rapport à FIX4 sur 652/731 origines, mais score 50,713 % vs COUNT 59,011 %, 120 réparations/180 dommages, −60 décisions correctes nettes, borne descriptive −12,037 points. Contre FIX4 : −4 décisions nettes, borne −4,350 points. BODY-CLOCK 53,427 % est meilleur que les autres bras de contenu segmenté sur ce lot, mais reste en dessous de COUNT ; FRESH 54,141 %. Aucune preuve d'attribution à l'entrelacement. ASYNC 50,723 % en 2019, contre COUNT 51,968 %. ETH/LTC ont des points bruts localement meilleurs que COUNT avec certains bras mais aucune borne positive face à COUNT ; les plus forts témoins LAST/COUNT restent non dépassés. Tous les chiffres comparatifs, NLL et réparations par classe dans [metrics.json](metrics.json). Les calendriers croisés réutilisent exactement la frontière de l'autre composante ; les votes ne sont pas un volume ni des prix de marché agrégés. L'amélioration locale H1 du BODY-CLOCK ne transporte pas ici. Aucun 60 % confirmé et aucune promotion.
