# BTC/USD quotidien 2012 : extension non acquise

La requête officielle bornée du 1er janvier au 31 décembre 2012 n'a renvoyé aucun fichier : délai de connexion dépassé à 12 s (curl 28). Aucun contrôle ni entraînement possible. Le [fonds quotidien natif 2013–2021](../20261219_d1_bitstamp_2013_2014_bridge/REPORT.md) reste inchangé. Cela ne démontre ni l'absence de données 2012, ni leur complétude. Ne pas relancer en boucle ; conserver l'année 2012 comme candidate seulement si une archive publiquement fiable se présente.

[Protocole](PROTOCOL.md) · [Contrôle prêt mais non exécuté](gate.py). Requête : endpoint public Bitstamp `/api/v2/ohlc/btcusd/`, `step=86400&limit=366&start=1325376000&end=1356912000`. Pas d'interpolation, aucun accès à la réserve ni nouveau score.
