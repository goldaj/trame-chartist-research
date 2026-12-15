# D1 · Découper à la disparition de zone commune ne bat pas la grille

Une coupe est déclenchée quand une bougie horaire clôturée n’a aucun chevauchement avec la zone commune du fragment. La grille témoin conserve le nombre de fragments et la dernière frontière ; les champs des fragments diffèrent dans **359/366 jours en 2020 et 361/365 en 2021**. Pas d'ordre supposé entre le haut et le bas d'une bougie. Précontrôle UTC et test de troncature passés.

| Prévisions de la hausse du BTC à J+1 | TWIN | Résumé commun seul | Frontières par intersection | Grille appariée |
| --- | ---: | ---: | ---: | ---: |
| 2020 | 56,652 % | 57,876 % | 55,230 % | 58,844 % |
| 2021 | 55,698 % | 54,950 % | 54,723 % | 56,341 % |

En 2020, l’écart de la coupe à la grille est **−3,615 points** (IC95 [−6,001 ; −1,114]). En 2021, **−1,617** point [−3,558 ; +0,577]. La grille n’a pas un avantage démontré sur TWIN (quasi +2,19 points 2020, IC95 [−0,125 ; +4,911], et +0,64 en 2021, [−0,888 ; +2,211]). Le candidat corrige 13 et 10 erreurs de TWIN, en ajoute 19 et 14. Une frontière réactive n’est donc pas automatiquement meilleure qu’une grille conservant son budget.

Rejouer au checkout TRAME avec `PYTHONPATH=. python check.py <lecteur et squelette du test volume D1 épinglé>`. Aucune réserve ni données individuelles.