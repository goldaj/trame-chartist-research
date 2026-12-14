# H1 — distinguer activité agrégée, étendue des exécutions et quantité

Douze journées BTCUSDT Binance, une par mois en 2019, **3 382 477 messages** vérifiés par empreinte. Les deux séries d'identifiants se suivent sans trou ni chevauchement à l'intérieur des fichiers (pas de garantie externe de réception). L'étendue des IDs est une mesure de fragmentation des messages, pas un nombre d'ordres signés. Prix Binance en USDT, cible inchangée sur BTC/USD Bitstamp. Aucune valeur postérieure à t−5 min.

20 des 288 origines opposent le signe du nombre agrégé et celui de l'étendue. Sur ce lot, **CUT vaut déjà 62,121 %**. Durée et dates ne permettent pas de présenter ce test comme confirmation des 60 %.

| Vote sur masque commun | Précision sur les 288 h | Réparations / dommages |
|---|---:|---:|
| Nombre de messages | 60,742 % | 1 / 5 |
| Étendue des IDs | 62,102 % | 7 / 7 |
| Quantité | 61,427 % | 7 / 9 |

L'étendue ne fait pas mieux que CUT local (delta −0,019 point, IC par jour de décision [−2,639 ; +2,358] points). Avec repli global sur 43 800 origines, **55,715 %** contre **55,714 % CUT**, variation sans portée ; même un choix parfait sur le masque atteint seulement 55,733 %. Aucun motif d'élargir cette règle sur les mêmes journées. Aucun nouvel appel réseau, ajustement ou accès à la réserve.

Source : [format public Binance](https://github.com/binance/binance-public-data/blob/master/README.md). Rejouer : `python h1_aggtrade_fragmentation_contrast.py printclock_sources exotic54/private_predictions.npz` en utilisant les empreintes des fichiers reçus. Sorties individuelles non publiées.
