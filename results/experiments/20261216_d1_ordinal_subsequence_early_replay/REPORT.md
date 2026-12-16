# J+1 — Le parcours ordinal n’améliore pas les années précédentes

| Précision directionnelle équilibrée | 2018 | 2019 |
|---|---:|---:|
| TWIN | 49,917 % | 52,500 % |
| Signe du jour | 47,643 % | 50,024 % |
| + bilan ordinal | 45,225 % | 52,484 % |
| + préférence de sous-séquence (figée) | 45,991 % | 51,403 % |
| Témoin par rotation | 47,688 % | 51,902 % |

La grammaire perd face à TWIN de −3,926 puis −1,097 points, face au témoin de −1,697 puis −0,499. Elle gagne +0,766 [−1,601 ; +3,348] puis perd −1,080 [−3,137 ; +0,824] point face à son parent ordinal. Brier plus mauvais que TWIN deux fois. Avec 2020/21, la direction ne bat TWIN que **sur 2021**, descriptivement, et le gain Brier vu dans la première épreuve ne remonte pas aux deux ans précédents. Pas de promotion de la sous-séquence sous ce décodeur.

345 origines d'initialisation, évaluation séquentielle sans redémarrage entre les deux années, tous les jours actifs, aucune cible future utilisée par le correcteur. Précontrôle UTC et fixture repris. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py wrapper.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Wrapper 2a4fb059d9cf8ffb30c70e41739b26f170a68d22, ancêtres attestés par empreinte. Années historiques exploratoires, pas une réserve confirmatoire.