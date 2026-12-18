# CPI et salaires réels BLS : 12 événements nominaux en 2021

**Qualification sur calendrier seulement.** Le [calendrier annuel archivé du BLS](https://www.bls.gov/schedule/2021/home.htm) associe douze publications CPI à douze publications Real Earnings à la même date et heure, 8 h 30 New York. C’est douze événements planifiés, pas vingt-quatre essais indépendants. Janvier 2021 couvre décembre 2020, et décembre 2021 couvre novembre 2021. Aucun document publié en 2022 n’entre dans cette grille.

| Jour de publication | Heure UTC nominale | Première origine H+1 nominale | Origines H prématurées si jointure à fin du mois | Origines J prématurées |
|---|---:|---:|---:|---:|
| 2021-01-13 | 13:30 | 14:00 | 302 | 13 |
| 2021-02-10 | 13:30 | 14:00 | 230 | 10 |
| 2021-03-10 | 13:30 | 14:00 | 230 | 10 |
| 2021-04-13 | 12:30 | 13:00 | 301 | 13 |
| 2021-05-12 | 12:30 | 13:00 | 277 | 12 |
| 2021-06-10 | 12:30 | 13:00 | 229 | 10 |
| 2021-07-13 | 12:30 | 13:00 | 301 | 13 |
| 2021-08-11 | 12:30 | 13:00 | 253 | 11 |
| 2021-09-14 | 12:30 | 13:00 | 325 | 14 |
| 2021-10-13 | 12:30 | 13:00 | 301 | 13 |
| 2021-11-10 | 13:30 | 14:00 | 230 | 10 |
| 2021-12-10 | 13:30 | 14:00 | 230 | 10 |

Sur la grille continue, les nombres totalisent **3 209 heures** et **139 jours** d’exposition prématurée au nouveau mois. Ce comptage ne mesure ni les données reçues à l’heure, ni les lignes réellement présentes dans CUT/TWIN, ni un taux de réussite. En pratique, chaque paquet de deux communiqués requiert deux preuves de réception. L’heure de New York tient compte de l’heure d’été ; la première origine J+1 est toujours le lendemain à 0 h UTC.

Une fenêtre événementielle de 1, 3, 6 ou 24 heures après le premier créneau ne peut modifier, même si toutes les annonces sont disponibles, que 12, 36, 72 ou 288 origines sur les 8 760 heures de 2021 (0,14 %, 0,41 %, 0,82 %, 3,29 %). Ce sont des plafonds d’activation, pas des plafonds de balanced accuracy. La seule annonce récente n’a donc pas la même couverture qu’un signal de régime persistant ; il faut tester les deux séparément, avec groupement par annonce et sans traiter les heures d’une même annonce comme des événements indépendants. Pas de score, de données de marché ni de réserve.
