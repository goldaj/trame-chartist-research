# Intérêt ouvert Bitcoin H+1 : gain local, non reproduit

[Protocole](PROTOCOL.md) · [Code](run.py) · [Collecteur](fetch.py) · [Agrégats et SHA-256](metrics.json)

Sur les **216 heures communes**, la variation de quantité d’intérêt ouvert avec délai simulé de 60 min fait **58,542 %** contre **56,552 %** pour CUT (+1,990 point, 24 corrections et 20 nouvelles erreurs). Mais elle perd en décembre 2020, et à 90 min le gain cumulé disparaît. **Le critère gelé n’est pas franchi.**

| Prévision H+1 | Déc. 2020 (120 h) | Mai 2021 (96 h) | Ensemble |
|---|---:|---:|---:|
| CUT | 59,149 % | 53,759 % | 56,552 % |
| Prix et volume | 54,505 % | 56,031 % | 55,326 % |
| Quantité OI, 60 min | 56,229 % | 61,189 % | 58,542 % |
| Quantité OI, 90 min | 54,616 % | 57,168 % | 55,763 % |
| Quantité OI, jours permutés | 56,229 % | 56,206 % | 56,252 % |

Précision équilibrée, mêmes heures et seules bougies entièrement passées ; 113 heures TRAIN, logistique fixée avant test et appliquée sans réentraînement MONITOR. L’intervalle bootstrap apparié par jour à 95 % du gain contre CUT est **[−3,685 ; +7,259] points** sur l’ensemble. Le score de Brier des probabilités baisse de 0,24221 à 0,23824, un résultat également exploratoire. Les chiffres de mai seuls ne constituent pas une confirmation.

Les 36 archives passent le contrôle d’intégrité. Le 22 mai 2021 est exclu intégralement : dix mesures de quantité ont une valeur non positive, incompatible avec le logarithme du protocole. 4 872 doublons strictement identiques sont écartés sur les autres jours. Il n’y a pas d’imputation. Le délai est une hypothèse de disponibilité, pas une heure de réception mesurée. La réserve 2022–2026 reste fermée et aucune donnée par cas n’est publiée.

Rejouer les trois lots `python3 fetch.py ARCHIVES 0` (puis 1 et 2) avec `OPENBLAS_NUM_THREADS=1 python3 run.py ARCHIVES REFERENCE_CUT`, où la référence CUT pré-2022 est vérifiée par son empreinte dans le script.