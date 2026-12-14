# WORLD — Kraken : couverture horaire signée en 2016

Sur BTC/USD spot, comparer Trades (maximum 500 lignes) et PostTrade (maximum 1 000) dans la fenêtre fixe du 1er décembre 2016, 12h00–13h00 UTC. Deux requêtes, sept secondes maximum par requête, arrêt sur 403/429. Validation : conserver seulement les transactions horodatées dans la fenêtre, publier les agrégats, les tailles et l'indicateur de pagination. Rapprochement conservateur : horodatage arrondi à la microseconde, prix, quantité ; aucune clé ambiguë n'est considérée comme certaine. Si Trades couvre la fenêtre et PostTrade non, ne pas qualifier d'horloge de publication. Aucun score, aucune donnée 2022–26, aucun ordre.

[Documentation Trades historique](https://support.kraken.com/articles/360029077772-python-code-to-retrieve-historical-time-and-sales-trading-history-) · [Documentation PostTrade](https://docs.kraken.com/api/docs/rest-api/get-post-trade).
