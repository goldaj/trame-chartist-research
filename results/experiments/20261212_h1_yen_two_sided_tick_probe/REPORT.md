# H+1 : sonde USD/JPY bid/ask arrêtée sur HTTP 429

[Protocole](PROTOCOL.md) · [Code](check.py) · [État de la sonde](METRICS.json). La première heure publique du fournisseur [Dukascopy](https://www.dukascopy.com/api/data/get/historical-data-export) a renvoyé **HTTP 429** ; la seconde n’a pas été demandée. La fixture de décodage détecte bien qu’un bid inchangé n’implique pas un milieu inchangé, mais **aucune cotation historique n’a été observée et aucun score n’a été calculé**.

Le dépôt de données privé atteste l’existence de l’archive USD/JPY bid d’un autre fournisseur ; elle n’est ni le carnet à deux côtés ni un cache accessible via le CLI de l’environnement actuel. Aucune réauthentification, requête payante ou contournement du 429. Prioriser un précontrôle borné sur une archive déjà disponible localement plutôt qu’une nouvelle tentative automatique sur ce fournisseur. Aucun prix, accès à la réserve ni interaction avec le bot.
