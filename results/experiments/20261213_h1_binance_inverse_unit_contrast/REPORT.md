# H+1 — la quantité et la valeur d’intérêt ouvert se contredisent

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats et SHA-256](metrics.json) · [Comparaison précédente entre produits](../20261211_h1_binance_inverse_oi/REPORT.md)

Binance Vision, **1er novembre 2021 uniquement**. ZIP et checksums officiels vérifiés : [BTCUSD_PERP inverse](https://data.binance.vision/data/futures/cm/daily/metrics/BTCUSD_PERP/BTCUSD_PERP-metrics-2021-11-01.zip) et [BTCUSDT linéaire](https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-2021-11-01.zip). Les deux archives contiennent chacune 288 points consécutifs de cinq minutes. Aucun remplacement de trou.

| Produit | Signes opposés à cinq minutes | Signes opposés entre points d’heure exacte |
|---|---:|---:|
| COIN-M BTCUSD_PERP | 75/287 (26,13 %) | 4/23 (17,39 %) |
| USD-M BTCUSDT | 81/287 (28,22 %) | 7/23 (30,43 %) |

Chaque ligne compare **au sein du même produit** les signes de variation des deux champs. La [documentation COIN-M](https://developers.binance.com/docs/derivatives/coin-margined-futures/market-data/rest-api/Get-Funding-Info) distingue notamment quantité en contrats et valeur en actif de base pour l'API ; on ne suppose ni unité commune entre les deux archives, ni horloge de réception. La variation de la valeur par quantité peut refléter une conversion de valorisation, pas des ouvertures ou fermetures de positions. Ne pas traiter les deux champs comme deux votes indépendants ; un pilote futur doit d'abord contrôler le champ de quantité et l'effet prix séparément, puis trouver une réception vérifiable. Les points H1 sont des prélèvements au repère horaire, pas des agrégats de flux.

Deux replays exacts : `python run.py` dans le dossier contenant les ZIP et les deux fichiers .CHECKSUM. Aucun modèle, cible BTC ou réserve. Données Binance Vision ; agrégats sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) selon les [conditions de la source](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md).