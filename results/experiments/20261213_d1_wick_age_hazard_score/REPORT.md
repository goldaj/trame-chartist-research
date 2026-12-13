# D1 : mieux répartir les coupes ne bat pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/` et lancer dans ce répertoire avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1` : `python research/trame_parallel/valid_midnight_marker.py && python check.py`. Horloge UTC, altération des labels du mois évalué et repli exact vérifiés.

| Bras | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Seuil par âge | 53,860 % | 0,247790 | 34 / 46 |
| Seuil unique | 54,037 % | 0,247781 | 42 / 51 |
| Coupe fixe h7 | 54,122 % | 0,247765 | 31 / 39 |
| Frontière de la semaine précédente | 54,029 % | 0,247795 | 36 / 46 |
| Durée seule | 54,410 % | 0,247741 | 1 / 3 |

Même série de **1 826 jours**, dont 1 706 ajustables, aucun changement de seuil de décision. Le candidat à la coupe par âge est à **−0,661 point** vs TWIN, IC95 apparié mensuel [−1,494 ; +0,233], et à −0,169 pt vs témoin retardé, IC [−0,863 ; +0,499]. Aucun passage du critère prévu. C'est l'exemple d'une amélioration structurelle mesurée indépendamment (répartition des frontières) qui ne donne pas une amélioration de direction avec cet alphabet et ce décodeur. Ne pas régler de nouveaux seuils d'âge sur ces scores ; préserver l'idée seulement pour une représentation qui ajoute effectivement une information différente. Aucun accès à la réserve.
