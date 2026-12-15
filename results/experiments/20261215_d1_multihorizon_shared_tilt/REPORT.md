# J+1 · Apprendre aussi les horizons courts ne renforce pas le jour suivant

Les signes H+4 et H+12 concordent avec le signe J+1 dans **63,2 % et 78,5 %** des 1 092 origines TRAIN. Ils sont bien corrélés à la cible, mais les donner comme objectifs auxiliaires à une pente partagée ne fait pas mieux que le modèle à objectif unique. Les trois étiquettes d’une même journée ne sont pas trois observations indépendantes. À la prévision, les deux valeurs auxiliaires ne sont jamais fournies au modèle.

| Bras | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Ajout appris sur J+1 seul | 55,19 % | 55,30 % |
| Ajout appris avec H+4 et H+12 | 54,45 % | 53,65 % |
| Même ajout, objectifs courts associés à d'autres dates TRAIN | 54,54 % | 54,76 % |

Le modèle à pente partagée fait 9 réparations et 17 dommages en 2021 (écart à TWIN −2,19 pp; IC95 % par mois −5,35 à +0,19), et dégrade aussi le Brier les deux années. Le placebo préserve la distribution jointe des signes à travers les horizons conditionnellement au mois et au signe J+1 dans l’apprentissage. Il bat la version réelle : pas d’argument pour retenir le partage de pente testé ici. Résultat limité à cette méthode et cette représentation.

[Protocole](PROTOCOL.md) gelé au commit `71b782bab60c60e3e8fe7f4bf4544df986b967ea`. Précontrôle UTC, mutation à t et correspondance des signes J+1 vérifiés; aucun label auxiliaire ne filtre les jours MONITOR. Rejeu CPU : `python check.py <archive-Bitstamp> <TWIN> ../20261215_h1_cross_venue_close_shape/check.py`, [comptes](metrics.json), [code](check.py). Réserve fermée.