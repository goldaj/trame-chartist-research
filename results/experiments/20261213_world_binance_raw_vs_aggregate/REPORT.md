# Binance : le flux preneur minute est identique dans deux archives du 3 janvier 2019

Comparaison [trades bruts](https://data.binance.vision/data/spot/daily/trades/BTCUSDT/BTCUSDT-trades-2019-01-03.zip.CHECKSUM) / [transactions agrégées](https://github.com/binance/binance-public-data#spot) sur **une seule journée**. Empreinte du brut vérifiée contre la source et empreinte de l'agrégé vérifiée contre le pilote H1. Les deux fichiers utilisent un ordre d'identifiants croissant et des horodatages d'exécution non décroissants.

- **199 812 lignes brutes / 190 800 agrégées**, soit 9 012 lignes en moins (4,51 % du nombre brut). Aucun enregistrement sentinelle invalide dans cette journée.
- **1 440/1 440 minutes** concordent exactement sur **les deux quantités par côté et le dernier prix**. Zéro inversion du signe du flux net ; les volumes sur chaque côté concordent aussi pour la journée entière.
- Le nombre de lignes ne mesure donc pas l'intensité brute des exécutions. À cette résolution et sur cette date, le fichier brut ne fournit **pas** une deuxième voie d'information de flux à ajouter au fichier agrégé. Une grammaire sur l'ordre interne ou le délai par milliseconde demande un contrôle distinct.

La concordance utilise deux représentations de la **même place** ; elle ne prouve ni exhaustivité de la bourse, ni première version, ni réception historique. Le prochain lot doit couvrir d'autres jours de semaine et inclure au moins une période référencée dans le registre de révision, sans ouvrir de données post-2021. Aucun score, label ni fit. Deux exécutions identiques.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py raw.zip raw.zip.CHECKSUM aggregate.zip`.
