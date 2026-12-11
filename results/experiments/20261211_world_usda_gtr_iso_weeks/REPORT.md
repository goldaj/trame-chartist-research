# WORLD · Bulletin USDA, trois horloges sous la même date

Cinq éditions USDA AMS de janvier 2020, relevé de la page 1. Les dates sont civiles et les âges se calculent à la date du bulletin, pas à l'heure de diffusion. L'océan est le **nombre de navires chargés** (pas le tarif), le rail le nombre national de wagons de grain, le diesel le prix américain. Hypothèse de contrôle : une jointure hebdomadaire unique ne garantit pas des fenêtres équivalentes entre les champs.

| Édition | Fin océan | Fin rail | Observation diesel | Âges océan/rail/diesel (jours) |
|---|---|---|---|---|
| [2020-01-02](https://www.ams.usda.gov/sites/default/files/media/GTR01022020.pdf#page=1) | 2019-12-26 | 2019-12-21 | 2019-12-30 | 7/12/3 |
| [2020-01-09](https://www.ams.usda.gov/sites/default/files/media/GTR01092020.pdf#page=1) | 2020-01-02 | 2019-12-28 | 2020-01-06 | 7/12/3 |
| [2020-01-16](https://www.ams.usda.gov/sites/default/files/media/GTR01162020.pdf#page=1) | 2020-01-09 | 2020-01-04 | 2020-01-13 | 7/12/3 |
| [2020-01-23](https://www.ams.usda.gov/sites/default/files/media/GTR01232020.pdf#page=1) | 2020-01-16 | 2020-01-11 | 2020-01-20 | 7/12/3 |
| [2020-01-30](https://www.ams.usda.gov/sites/default/files/media/GTR01302020.pdf#page=1) | 2020-01-23 | 2020-01-18 | 2020-01-27 | 7/12/3 |

Le rail a neuf jours de moins de fraîcheur que le diesel dans les cinq éditions. L’océan est systématiquement âgé de sept jours. Au changement d’année, l’édition du 2 janvier combine deux semaines ISO de 2019 (rail et océan, distinctes) et la première semaine ISO de 2020 (diesel). Un masque de présence uniforme ne capture ni ces âges, ni la provenance (EIA pour le diesel, AAR pour le rail). Déclenchement prudent au lendemain de la date d'édition, en heure de Washington, comme hypothèse de rejeu distincte d'une première diffusion prouvée. Pour rétrograder à la date/heure de l'agence source, une preuve contemporaine propre à la source reste nécessaire. Pas de score BTC, pas d'ajustement, aucune réserve lue.
