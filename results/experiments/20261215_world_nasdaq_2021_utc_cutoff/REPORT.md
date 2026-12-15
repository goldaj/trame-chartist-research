# WORLD : 85 clôtures annoncées seraient anticipées d’une heure à 20 h UTC

Le [calendrier Nasdaq 2021](https://www.nasdaqtrader.com/content/technicalsupport/2021tradingcalendar.pdf) donne 252 séances d'actions. L'[avis UTP de Thanksgiving](https://www.nasdaqtrader.com/TraderNews.aspx?id=UTP2021-15) distingue 16 h à New York les jours ordinaires et 13 h le vendredi écourté du 26 novembre. Les [dates de changement d'heure américaines](https://www.weather.gov/media/mdl/SHEF_CodeManual_5July2012.pdf#page=116) sont vérifiées par conversion `America/New_York`.

| Clôture de séance programmée | Séances | Première origine H1 strictement après |
|---|---:|---|
| 18 h UTC, séance écourtée | 1 | 19 h UTC |
| 20 h UTC, heure d'été | 166 | 21 h UTC |
| 21 h UTC, heure standard | 85 | 22 h UTC |

Un raccourci fixé à 20 h anticipe 85 séances d'une heure et retarde la séance raccourcie de deux heures. Un raccourci 21 h n'anticipe pas l'horaire annoncé mais retarde 167 séances, soit 169 heures cumulées. Le 12 mars et le 15 mars, les clôtures prévues passent de 21 h à 20 h UTC, puis remontent de 20 h à 21 h entre le 5 et le 8 novembre. Le filtre strict rejette par définition l'origine exactement à l'heure de clôture ; il ne prouve pas qu'à l'heure suivante la valeur de l'indice ou de son archive était effectivement arrivée. L'heure de séance est un plancher, pas un horodatage d'observation du flux GIDS/FRED. Aucun cours, score ou prétention de réception. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `node check.js`.