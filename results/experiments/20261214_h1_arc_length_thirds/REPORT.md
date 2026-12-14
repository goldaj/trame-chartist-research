# H+1 — trois segments de distance parcourue

**Négatif.** La coupe selon la variation cumulée fait mieux que les deux règles témoins sur les mêmes dates d’activation, mais nettement moins bien que CUT. Aucun modèle ajusté.

| Règle | Précision équilibrée, 8 757 heures 2021 | Avec CUT ailleurs, 43 800 h | Réparations / dégâts |
|---|---:|---:|---:|
| CUT | 53,814 % | 55,714 % | — |
| Tiers de distance | 51,208 % | 55,192 % | 1 162 / 1 390 |
| Coupe fixe 20/40 min | 50,894 % | 55,131 % | 1 153 / 1 409 |
| Signe net de l’heure | 50,179 % | 54,986 % | 1 201 / 1 519 |

4 743 heures déclenchent le remplacement potentiel ; 2 552 directions changent effectivement pour la coupe mobile. Delta exploratoire local de −2,606 points (IC95 % par jours [−3,747 ; −1,419]). Ne pas inverser le vote après avoir vu les cibles. Le découpage relatif décrit un peu mieux les heures chaotiques que les deux règles directionnelles naïves ici, sans capturer mieux que CUT l’information utile à la prévision. Il n’y a pas d’intervalle publié pour le petit écart vis-à-vis du témoin.

Contrôles mécaniques exécutés : progression, aller-retour, multiplication positive, plat, refus d’un début ou d’un suffixe de longueur incorrecte, embargo horaire exact entre dernière donnée et origine. La règle n’est jamais mise à jour après émission ; pas de preuve de stabilité des frontières sur heure inachevée. Archive et M1 épinglés dans le [code](arc_thirds.py), aucune écriture de prix ou prévision au cas par cas.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python arc_thirds.py input/BTCUSD_bitstamp_1min_2021.csv.gz exotic54/private_predictions.npz`
