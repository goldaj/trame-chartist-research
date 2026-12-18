# Jointure CFTC : disponibilité de la version, pas date d'observation

Ce garde empêche les jointures révélées comme risquées par [l'audit or COMEX](../20261218_cftc_gold_positioning_vintage_gate.md). Il exige un horodatage avec fuseau, une version et la référence d'une preuve de réception exacte. Le producteur des données doit vérifier cette preuve et ne passer qu'un seul produit, format et ensemble de champs ; le code n'authentifie pas une URL et ne fabrique pas une heure à partir d'une date de bas de page.

Le garde prend la dernière observation effectivement connue à l'origine, puis sa version la plus récente déjà disponible. Il refuse les ambiguïtés entre versions, les données dont l'heure précède un jour de version imposé, les origines de la réserve dès 2022 et les valeurs trop anciennes selon un plafond explicite. S'il n'y a pas de mesure admissible, la fonction ne renvoie pas de valeur ; le backtest apparié devra comptabiliser l'absence plutôt que la combler.

Tests exécutés sur les douze cas de date vérifiés et la notice de correction, dont les heures restent toutes nulles, plus des **fixtures synthétiques** de correction, ancienneté, fuseau, doublon et coupure. Ils ne datent aucune valeur de marché et ne donnent aucun score BTC.

`python research/macro/cftc_vintage_gate/test_gate.py research/macro/20261218_cftc_gold_clock_fixtures.json`
