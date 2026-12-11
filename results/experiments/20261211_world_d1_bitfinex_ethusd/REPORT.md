# WORLD · ETH/USD qualifié comme deuxième actif spot

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_d1_bitfinex_ethusd.py). Deux requêtes [publiques Bitfinex](https://docs.bitfinex.com/reference/rest-public-candles) strictement bornées avant 2022, toutes les lignes validées à minuit UTC avec OHLCV cohérentes. Empreintes du brut et du fichier normalisé conservées, aucune donnée ou prévision par cas publiée.

- **TRAIN** : 271 bougies du 2016-03-09 au 2016-12-11. Avec 31 jours complets jusqu'à t−3 jours sur le calendrier 2016 retenu, **207/346 origines (59,83 %)**. La première date servie ne prouve pas nécessairement la date exacte du premier trade.
- **Lot 2020–21** : 765 bougies avec échauffement, du 2019-11-28 au 2021-12-31. **731/731** origines ont leurs clôtures requises sur ce flux. La jonction avec BTC peut retirer des origines et doit être mesurée avant fit.

Prochaine étape : comparer, sur les mêmes dates, BTC seul, ETH en plus, un ratio ETH/BTC calculé sur clôtures simultanées et des différences normalisées ; le ratio est une relation de deux actifs, pas une troisième source indépendante. Pour la [fermeture de retournement du ratio](../20261211_gram_relative_quote_stable_normalized_leader/REPORT.md), garder 40 occurrences TRAIN minimum. Ne pas déplacer des dates déjà évaluées dans TRAIN pour combler les trous. Aucun fit sur ce cycle ni réserve.

[Métriques et provenance](metrics.json).
