# GRAM · Le budget d’absorption n’émet que quatre fois

[Code](check.py) · [Règle et contrôle synthétique](../20261212_gram_micro_absorption_budget/REPORT.md) · [Éditions d'époque](../20261212_h1_cftc_micro_vintages_verified/REPORT.md). Sur **33 transitions** standard/micro, le budget normalisé ouvre six fragments et en ferme quatre (trois sur deux éditions, un sur quatre). Le témoin sans amplitude remplace chaque variation par son signe, garde le même automate, ouvre sept fragments et en ferme cinq (tous en deux éditions).

Les quatre dates de fermeture du budget sont aussi dans le témoin ; trois tokens sont exactement identiques, durée et sens compris. La différenciation synthétique existe, mais elle ne procure **aucune date supplémentaire** sur cet échantillon, trop petit pour un fit. Préfixes vérifiés. Ne pas traiter des heures répétées comme de nouvelles éditions.

Rejeu : même [manifeste](../20261212_h1_cftc_micro_2021_panel/publication_dates.json) et JSON local [collecté](../20261212_d1_cftc_micro_api_reconciliation/check.py), `python check.py MANIFESTE JSON_LOCAL`. Variations en dixièmes de BTC, calcul exact en entiers. Aucun prix, score, label ni ordre, réserve intacte.
