# WORLD · Davantage de passé n’améliore pas la prochaine clôture du VIX

**4 532 clôtures** du corpus combiné. Les **31 fenêtres qui chevauchent la réforme d’octobre 2014** ont été exclues du TRAIN. Mêmes **253 séances de test en 2020 et 252 en 2021** pour chaque variante. VIX indice autonome, pas un futur ni un score de BTC.

| TRAIN | 2020 : simple / adaptatif / grille | 2021 : simple / adaptatif / grille |
| --- | ---: | ---: |
| Récent FRED, 1 207 / 1 460 cas | 56,072 / 54,508 / 56,915 % | 55,357 / 54,554 / 54,196 % |
| Après réforme, 1 268 / 1 521 cas | 55,072 / 53,705 / 55,662 % | 54,375 / 54,643 / 54,018 % |
| Avant réforme, même effectif | 52,163 / 50,092 / 52,909 % | 51,964 / 51,250 / 53,393 % |
| Deux régimes, 3 945 / 4 198 cas | 52,106 / 52,205 / 51,656 % | 50,982 / 52,143 / 52,768 % |

À effectif égal, le simple entraîné après la réforme dépasse celui entraîné avant de **2,909** puis **2,411** points ; les IC95 appariés recouvrent zéro. Le mélange des deux régimes sous-performe le TRAIN récent malgré davantage de données. Le meilleur bras adaptatif post-réforme oscille autour de sa propre base (écart −1,367 et +0,268 point). Les différences de période et de construction de l’indice coïncident et ne peuvent pas être isolées ici.

Rejouer au checkout avec `python check.py <lecteur archive VIX épinglé> <pilote simple VIX épinglé> <miroir historique épinglé> <cache FRED épinglé>`. [Vérification du raccord](../20261215_world_vix_archive_regime_bridge/REPORT.md). Aucune validation indépendante, ni disponibilité historique exacte, ni réserve ou prix individuels publiés.