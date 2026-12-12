# WORLD — Les archives officielles livrent les quatre années nominal / réel

[Protocole](PROTOCOL.md) 30854f7 et [repli gelé](ADDENDUM.md) ab2364e. Le téléchargement Fed H.15 (DGS10) a expiré, donc **aucun verdict d'alias Fed**. Le manifeste public `https://home.treasury.gov/api/rates/manifest.json` de la page officielle Treasury a fourni les empreintes des CSV [2010–2019](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rate-archives/par-yield-curve-rates-2010-2019.csv) et [2021](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rate-archives/par-yield-curve-rates-2021.csv), vérifiées avec leurs tailles exactes. Seules les quatre années gelées sont extraites. Le nominal 2017 reproduit exactement l'XML de la première passe sur 250/250 dates et valeurs.

| Année | Nominal | Réel | Appariés | Sans paire |
|---|---:|---:|---:|---:|
| 2015 | 251 | 251 | 251 | 0 |
| 2016 | 250 | 250 | 250 | 0 |
| 2017 | 250 | 250 | 250 | 0 |
| 2021 | 251 | 251 | 251 | 0 |

Rejeu : fournir les CSV nommés `2010-2019.csv` et `2021.csv` sous `tmp-world-nominal-alias`, puis `python check.py` depuis la racine des téléchargements ; HTML et manifeste ne sont pas nécessaires après vérification. Disponible pour tests à cohortes fixes, pas pour affirmer une publication exacte à l'heure. Garder retard prudent, date du changement de méthode et identité C=N−R. Aucune valeur ni consultation de la réserve, pas de score.
