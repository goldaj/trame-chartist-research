# VALID · Transfert nominal J+1 de Bitstamp USD à Bitfinex USD

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_d1_nominal_bitfinex.py). Deux replays identiques et reproduction du modèle gelé sur 348 clôtures TRAIN 2013–16 (55,639 % Bitstamp sur le lot complet). Bitfinex est désormais indexé par la **clôture** UTC et non par le début de bougie ; le lot a **730 jours communs** en 2020–21. Le premier jour manque d'un jour d'échauffement à l'index de clôture ; aucune donnée ne l'a rempli. Les 731 jours du [contrôle WORLD](../20261211_world_d1_bitfinex_source/REPORT.md) étaient calculés sur l'index fournisseur à l'ouverture. Aucune réestimation sur Bitfinex.

| Bras (mêmes 730 jours, cible Bitstamp) | Précision équilibrée | Brier |
| --- | ---: | ---: |
| TWIN | 56,403 % | 0,246454 |
| Variables et masque Bitstamp USD | 57,835 % | 0,246207 |
| Variables et masque Bitfinex USD | 57,458 % | 0,246127 |
| Variables Bitfinex sur masque Bitstamp | 57,308 % | 0,246273 |
| Variables Bitstamp sur masque Bitfinex | 57,609 % | 0,246284 |

- Bitfinex vs TWIN : **+1,055 point**, IC95 % mensuel apparié [−0,332;+2,490] ; après correction des comparaisons, borne inférieure −0,635 point. Bitfinex vs Bitstamp : −0,377 point, IC95 % [−1,240;+0,462]. Signal brut transférable sur cette période, gain non établi.
- 213 clôtures Bitstamp, 203 Bitfinex, 184 communes. Facteur 2 sur OHLC n'altère ni les champs ni les masques. Bitfinex modifie 32 décisions (4,38 %), avec **20 corrections et 12 nouvelles erreurs**, comptées au seuil canonique de la référence. Un filtre oracle conservant seulement les 20 corrections effectivement observées sur ce lot plafonne à **59,091 %** ; cela ne borne pas d'autres décisions ou règles.
- Même période chronologique que le développement, donc **pas** de confirmation indépendante ni promotion. Réserve fermée ; le seuil de 60 % n'est pas atteint.

[Métriques](metrics.json).
