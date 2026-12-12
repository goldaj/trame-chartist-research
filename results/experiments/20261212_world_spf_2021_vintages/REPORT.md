# SPF 2021 — Quatre mises à jour pour 365 jours, pas 365 signaux nouveaux

[Protocole](PROTOCOL.md) · [Code](check.py). Les quatre PDF d'origine 2021 et les dates du [calendrier Fed de Philadelphie](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/spf-release-dates.txt) concordent. Les PDF suivent le motif `2021/spfqQ21.pdf?la=en` de la série officielle. Ces éditions closent le recensement de **20 publications d'origine 2017–21** ([2017–18](../20261212_world_spf_2017_18_vintages/REPORT.md), [2019–20](../20261212_world_spf_2019_20_vintages/REPORT.md)).

| Date publique | Remise → diffusion | CPI10 / PCE10 | Révision du même horizon |
|---|---:|---:|---|
| 12 février | 3 j | 2,20 / 2,03 % | nouvelle fenêtre |
| 14 mai | 2 j | 2,30 / 2,10 % | +10 / +7 pb |
| 13 août | 3 j | 2,44 / 2,20 % | +14 / +10 pb |
| 15 novembre | 6 j | 2,55 / 2,30 % | +11 / +10 pb |

Avec mise en vigueur prudente au lendemain UTC, l'édition de novembre 2020 se répète pendant 43 jours de 2021, puis les quatre éditions 2021 occupent respectivement **91, 91, 94, 46 jours**. Âge médian 45 jours, maximum 93. La remise créerait **14 jours** cumulés de disponibilité anticipée en 2021 et **79 jours** sur les 20 éditions 2017–21. Les révisions CPI/PCE ont le même signe sur trois des trois transitions comparables cette année, mais une amplitude différente. La nouvelle ligne 2021–30 est distincte du bloc 2020–29 reporté au premier trimestre.

**Utilisation possible :** comme état lent ou comparaison de deux constructions du taux réel, pas une grammaire autonome d'annonces à H+1. Aucun horaire de diffusion certifié et une valeur SPF peut être répétée jusqu'à 94 fois dans une régression quotidienne de 2021. Comparer calendrier/âge seul et décalage d'une édition ; distinguer la partie nominale qui bouge chaque jour de la partie SPF qui ne bouge qu'à la publication. Date et âge ne prouvent aucun lien avec BTC. Rejeu avec `pdftotext -layout` et `python check.py DOSSIER` ; le code imprime les quatre empreintes et agrégats. Aucun fit, score ou accès réservé.