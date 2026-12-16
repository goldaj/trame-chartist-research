# WORLD · Le seuil de demande à sept ans se sature en 2021

Les **60 émissions mensuelles 2015–2019** établissent les seuils fixés sans prix BTC : part de dealers supérieure à **30,154 %** (quartile haut), ratio offres/accepté inférieur à **2,44** (quartile bas). Les parts compétitives se somment exactement sur l’ensemble des 84 émissions. Aucun historique de taux secondaire n’est employé.

| Fenêtre | Ratio bas seul | Part dealers haute seule | Les deux | Aucun |
|---|---:|---:|---:|---:|
| 2015–2019 | 4 | 6 | 9 | 41 |
| 2020 | 5 | 0 | 0 | 7 |
| 2021 | 11 | 0 | 1 | 0 |

Le ratio classerait **chaque adjudication de 2021** en demande faible, mais un seul cas est aussi dans le quartile haut historique de part des dealers. L’absence de variabilité du ratio dans cette année interdit de l’interpréter comme un déclencheur d’événement. Les seuils restent utiles comme description de changement de régime, mais une variation relative entre adjudications comparables doit être testée séparément plutôt que d’optimiser un seuil sur les résultats BTC. Les données rétrospectives ne datent pas la première réception.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json), commande `python check.py REPERTOIRE`. Fichier `7y2015_19.json` : [API Fiscal Data bornée](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?filter=auction_date%3Agte%3A2015-01-01%2Cauction_date%3Alte%3A2019-12-31%2Coriginal_security_term%3Aeq%3A7-Year&page%5Bsize%5D=90&sort=auction_date) ; `7y2020_21.json` : [panel précédent](../20261216_world_treasury_7y_bid_mix_panel/REPORT.md). Aucun score, réserve fermée.
