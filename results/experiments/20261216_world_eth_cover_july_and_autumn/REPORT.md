# WORLD — Juillet 2021 ETH/USDT récupéré et chauffe de trois mois qualifiée

| Paire et mois | Clôtures horaires valides | Couverture |
|---|---:|---|
| ETH/USDT, juillet 2021 | 744/744 | Mois absent du cache antérieur suite à une erreur réseau, pas du marché |
| ETH/USDT et ETH/BTC, octobre 2019 | 744/744 chacune | Complets |
| ETH/USDT et ETH/BTC, novembre 2019 | 716/720 chacune | Quatre ouvertures horaires absentes par paire |

Les cinq ZIP viennent de l’[archive officielle Binance](https://github.com/binance/binance-public-data), leur empreinte correspond au fichier fournisseur, et toutes les lignes retenues contiennent des transactions. Les quatre heures manquantes de novembre coïncident dans les deux séries : ouvertures 02:00 et 03:00 UTC les 13 et 25 novembre. Cela ne permet pas de trancher le motif de l’absence ; aucune minute ni clôture n’est interpolée. Avec les 744 heures de [décembre](../20261216_world_eth_quote_history_pretraining/REPORT.md), la source autorise une chauffe jusqu’à environ 90 jours avec repli autour des interruptions (2 204 heures brutes par paire avant fenêtrage).

Juillet 2021 doit être admis seulement dans un rejeu versionné distinct, sans réécrire les rapports calculés avec le cache antérieur. L’empreinte du ZIP ETHUSDT de juillet est `7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241`. `python check.py` reproduit le manifeste compte/horloge/empreinte ; aucune donnée de prix mise en dépôt ni nouveau score.
