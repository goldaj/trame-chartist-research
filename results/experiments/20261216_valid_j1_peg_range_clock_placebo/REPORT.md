# VALID — Le témoin d’étendue des stablecoins ne valide pas 60 % à J+1

| Direction équilibrée BTC | 2020 | 2021 |
|---|---:|---:|
| Étendue observée ≥10 pb | 61,787 % | 54,533 % |
| Borne basse mensuelle unilatérale à 95 % | 58,335 % | 51,122 % |
| Médiane des placebos à même activation par mois | 60,411 % | 54,506 % |
| Placebos qui atteignent 60 % | 2 687/4 000 | 0/4 000 |
| Placebos au moins aussi hauts que le score observé | 349/4 000 | 1 624/4 000 |

En 2020 aucun retrait d’un mois entier ne fait passer sous 60 % (minimum 61,053), mais une majorité des rotations conservant la quantité de jours actifs par mois dépasse déjà ce seuil sur ce même lot, et la borne basse reste sous 60 %. La quantité d’activation et le profil mensuel expliquent donc une part plausible de l’effet, sans le quantifier causalement. En 2021, l’étendue reste sous TWIN 55,698 %. Pas de promotion de la règle ni de réglage du seuil.

Le tirage déplace les drapeaux parmi les jours admissibles de chaque mois, sans promettre de conserver tous les écarts calendaires entre jours. Les ratios de placebos sont descriptifs, pas des p-valeurs. Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`, [sources et protocoles](../20261216_d1_peg_crossing_pressure_gate/REPORT.md), précontrôle D1 et tests d’activation passée. Aucune réserve.
