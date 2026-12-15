# VALID · Retarder toutes les clôtures masque ce qui se passe quand seul l'ETH est frais

Même support que le [comparatif natif](../20261215_d1_eth_summary_cross_venue_native/REPORT.md), avec mêmes 184 jours en 2020 S2 et 365 en 2021. Contrôle croisé du **délai d’un jour** imposé à chaque entrée, sans toucher à la cible BTC. Les deux bras du précédent test sont reproduits.

| Place et règle d’entrée | 2020 S2 | 2021 |
| --- | ---: | ---: |
| TWIN | 55,903 % | 55,698 % |
| Bitstamp, deux dates nominales | 56,399 % | 56,060 % |
| Bitstamp, ETH seul retardé | 57,490 % | 55,484 % |
| Bitstamp, BTC seul retardé | 59,375 % | 56,006 % |
| Bitstamp, deux retardés | 55,605 % | 52,543 % |
| Binance, deux dates nominales | 56,151 % | 56,060 % |
| Binance, ETH seul retardé | 58,185 % | 54,922 % |
| Binance, BTC seul retardé | 58,681 % | 55,725 % |
| Binance, deux retardés | 54,911 % | 53,078 % |

Quand seul le BTC est retardé, le score est ponctuellement au-dessus du bras sans retard en 2020 S2 sur les deux places ; l’écart disparaît en 2021. Face à TWIN les IC95 appariés recouvrent zéro, y compris pour le **59,375 %** Bitstamp S2 2020 (écart **+3,472 points**, IC95 [−0,0005 ; +7,273]). Conserver l’ETH nominal plutôt que le retarder est au-dessus de l’autre retard simple dans les quatre comparaisons centrales, mais ça ne valide ni une contribution autonome de l’ETH, ni son horodatage réel de réception. Le bloc de 2020 est court et le TRAIN ne contient que 135 jours.

Rejouer au checkout avec `PYTHONPATH=. python check.py <pilote natif épinglé> <arguments et caches du pilote>`. Aucun niveau, score individuel ou accès à la réserve.