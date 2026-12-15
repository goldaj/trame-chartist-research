# WORLD · La boucle stricte ne se transfère pas au S&P 500

Cible : direction à la prochaine clôture publiée de l’[indice S&P 500](https://fred.stlouisfed.org/series/SP500), pas SPY ni future. Archive 2017–21 : 1 259 clôtures ; 491 cas d’apprentissage en 2017–18. Modèles gelés fin 2018.

| Lot | Rendements seuls | Boucle stricte | Boucle libre | Persistance |
|---|---:|---:|---:|---:|
| 2019–20 (504) | 48,027 % | 47,823 % | 48,163 % | 46,122 % |
| 2021 (251) | 48,708 % | 47,462 % | 49,294 % | 47,993 % |

Le contraste directionnel strict −0,204/−1,246 point ne reproduit pas les petits gains exploratoires du Brent. IC95 mensuels appariés [−2,419 ; +2,116] / [−5,255 ; +2,253] points. La boucle stricte fait autant de réparations que de dégradations (17/17, puis 25/25) mais les poids par classe diffèrent. Brier quasi égal en 2019–20, plus mauvais en 2021 (0,254240 contre 0,251819). La boucle libre ne dépasse pas 50 % et ses gains incluent zéro. Les supports d’apprentissage diffèrent entre actifs ; ne pas en déduire une différence intrinsèque sans cohorte et budget appariés. La persistance est une prédiction binaire dure, non calibrée.

Rejouer `OPENBLAS_NUM_THREADS=1 python check.py ../20261215_world_gld_epoch_pool/check.py fichier-SP500-2017-2021.csv`. Les dates publiées sont des étiquettes de clôture, pas des réceptions historisées. Aucun prix, cas individuel, résultat de trading ni donnée 2022–26.
