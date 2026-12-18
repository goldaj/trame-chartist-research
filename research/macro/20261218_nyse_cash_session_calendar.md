# Horloge actions : calendrier NYSE publié vs fenêtre mécanique 09:30–16:00

Ce contrôle complète le [test des heures nominales de New York](../../results/experiments/20261218_d1_new_york_clock/REPORT.md), sans le modifier. Il sépare un découpage du temps BTC d'une information réellement produite pendant une séance actions américaine.

Le [calendrier NYSE Group publié le 9 décembre 2019](https://ir.theice.com/press/news-details/2019/NYSE-Group-Announces-2020-2021-and-2022-Holiday-and-Early-Closings-Calendar/default.aspx) donne neuf fermetures de semaine en 2020 et neuf en 2021. Fermetures anticipées du marché au comptant à 13 h ET le 27 novembre et le 24 décembre 2020, et le 26 novembre 2021, distinctes des heures d'options et du crossing. Sur les **dates civiles** 2020–21 :

| Année | Dates civiles | Week-ends | Jours fériés fermés hors week-end | Séances raccourcies | Dates avec fenêtre nominale inexacte | Minutes nominales hors fenêtre planifiée |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 366 | 104 | 9 | 2 | 115 | 44 430 |
| 2021 | 365 | 104 | 9 | 1 | 114 | 44 250 |

Ces **229 dates sur 731 (31,3 %)** portent soit une fermeture régulière soit une fenêtre nominale trop longue. Calcul : (390\) minutes pour une date fermée et (180\) minutes pour une clôture anticipée. Ce sont des comptes de dates civiles, pas les comptes de la cohorte décalée de l’expérience BTC. La grille de prévision doit joindre la vraie date locale de la fenêtre d’information, pas la date de clôture de la cible. Une clôture NYSE à 13 h ET sur les trois dates d'hiver correspond à 18 h UTC, contre 21 h UTC pour la fenêtre nominale.

Le calendrier annuel seul n'est pas une preuve de l'ouverture effective ou d'une donnée reçue. Exemple de TRAIN hors calendrier régulier : le [NYSE a annoncé le 1er décembre 2018 une fermeture exceptionnelle le 5 décembre](https://ir.theice.com/press/news-details/2018/New-York-Stock-Exchange-to-Honor-President-George-H-W-Bush/default.aspx). Pour un code causal, joindre la version de calendrier disponible à l'origine, conserver séparément révisions, fermetures exceptionnelles et incidents, et vérifier la disponibilité effective des clôtures/volumes avant de les mesurer. Un jour fermé n'est pas un rendement nul ; indiquer la vétusté du dernier prix ou exclure de façon appariée. Ne pas traiter les heures de début et fin affichées comme reçus de données.

Ce contrôle ne charge aucun prix, ne prétend pas avoir épuisé les fermetures non planifiées de 2020/21, et n'ouvre ni modèle ni réserve. Voir le [reproducteur](20261218_nyse_cash_session_calendar.mjs) pour les dates publiées et le décompte.
