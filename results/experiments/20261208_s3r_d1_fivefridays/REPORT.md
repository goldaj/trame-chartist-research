# D1-606 FIVEFRIDAYS — cinq dates certaines, heures non vérifiées

[Protocole](PROTOCOL.md) gelé avant l’audit (5527647226b128f0649bc44f8c4ae12af7f9ddcd). Vérifiés les cinq vendredis de l’inventaire [D1-604](../20261208_s3r_d1_crudegasclock/REPORT.md), ainsi que l’en-tête de l’édition qui les précède immédiatement. Les dates de publication et semaines observées sont confirmées. **0/5** heures d’annonce antérieures vérifiées pour le contenu pertinent de la Table 4. Les archives de calendrier demandées n’ont pas été accessibles sur la période ; cela ne prouve pas qu’aucun horaire ait été publié.

| Édition vérifiée | Semaine finissant | Première origine D1 prudente UTC | Si on imputait le mercredi |
|---|---|---|---|
| [2018-12-28](https://www.eia.gov/petroleum/supply/weekly/archive/2018/2018_12_28/wpsr_2018_12_28.php) | 2018-12-21 | 2018-12-30 00 h | 2018-12-28 00 h |
| [2019-01-04](https://www.eia.gov/petroleum/supply/weekly/archive/2019/2019_01_04/wpsr_2019_01_04.php) | 2018-12-28 | 2019-01-06 00 h | 2019-01-04 00 h |
| [2019-12-27](https://www.eia.gov/petroleum/supply/weekly/archive/2019/2019_12_27/wpsr_2019_12_27.php) | 2019-12-20 | 2019-12-29 00 h | 2019-12-27 00 h |
| [2020-01-03](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_01_03/wpsr_2020_01_03.php) | 2019-12-27 | 2020-01-05 00 h | 2020-01-03 00 h |
| [2021-01-22](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_01_22/wpsr_2021_01_22.php) | 2021-01-15 | 2021-01-24 00 h | 2021-01-22 00 h |

Imputer le mercredi admet les cinq annonces **deux jours trop tôt** à prudence égale, dès le vendredi à minuit UTC. Il ne faut pas transposer le [mercredi ordinaire 10 h 30 ET](https://www.eia.gov/Todayinenergy/detail.php?id=43375) à ces exceptions. En plus, [la documentation de diffusion](https://www.reginfo.gov/public/do/DownloadDocument?objectID=732002#page=12) distingue les tableaux sélectionnés (10 h 30) et le rapport complet (13 h) sur son calendrier de référence ; aucun de ces horaires n’est appliqué ici sans date et périmètre. La borne +1 h sur une heure publiée reste inconnue plutôt que simulée. La règle conservatrice (06 h UTC du jour calendaire suivant, première origine D1 strictement plus tard) fait bien l’objet d’un rejeu déterministe.

[Métriques](metrics.json), `node research/token_grammar/fivefridays_d1.mjs`. Aucun prix, aucun delta réextrait, aucun BTC ni étiquette de réserve. Conserver la règle et ne retenter l’heure exacte qu’avec une archive de calendrier contemporaine.
