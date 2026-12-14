# VALID — À volume égal, le flux dominant peut inverser son avance avant la fin

Sur 300 fenêtres Bitfinex BTC/USD, les achats et ventes sont appariés par seuils fixes, sans classer artificiellement les exécutions partageant une milliseconde. Vingt rangs maximum ; le mot émet lorsque les **deux** côtés ont atteint le rang qui inverse le signe de l’avance.

| Unité d’activité | Mots avec inversion | Aussi détectés au compteur d’exécutions | Sens opposé au volume net à clôture | Avance illégitime médiane si on prend le premier côté |
|---|---:|---:|---:|---:|
| 0,1 BTC | **145** (38/45/62 par année) | 96 (12 mêmes timestamps d’émission) | 26 | 28,719 s |
| 1 BTC | **120** (35/30/55) | 70 (2 mêmes timestamps d’émission) | 29 | 51,965 s |

À 0,1 BTC, 102 inversions sur 145 conservent le même sens à la dernière paire ; 44 des 96 inversions communes au comptage ont un sens opposé dans les deux règles, sans prétendre qu’elles émettent au même instant. Ce contrôle isole une distinction observable, à l’inverse d’un simple réencodage de volume net. Il ne prouve pas l’utilité directionnelle ; il faut attendre le corpus achevé et contrôler disponibilité de réception et biais d’activité avant fit. Le maximum d’avance illégitime est ~295 s à 0,1 BTC ; ce n’est pas une latence de l’exchange.

Gel `3bd5e7a58ed758ca2f8154f54f9e5049474de0e4` ; rejeu `python run.py CACHE_BITFINEX_GELÉ`. Aucun label ni données individuelles exportés.
