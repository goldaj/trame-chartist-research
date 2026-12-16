# Intérêt ouvert Bitcoin H+1 : gain local, non reproduit

[Protocole](PROTOCOL.md) · [Code corrigé](replay_cut_prior.py) · [Collecteur](fetch.py) · [Agrégats et SHA-256 corrigés](metrics_cut_prior.json)

**Rectification.** La première exécution classait les probabilités à 0,5. CUT utilise en réalité son seuil d'origine par heure (`probabilité > prior`). Le rejeu ci-dessous rétablit ce seuil pour tous les bras, sans modifier les probabilités, les cohortes ni le réglage. [Première version conservée](https://github.com/goldaj/trame-chartist-research/blob/356a9edc3da2e94d9a4dd12df3221caf9340b4e1/results/experiments/20261216_trame_h1_binance_oi_late_panel/REPORT.md).

Sur les **216 heures communes**, la variation de quantité d’intérêt ouvert avec délai simulé de 60 min fait **59,820 %** contre **58,302 %** pour CUT (+1,518 point, 20 corrections et 17 nouvelles erreurs). Elle perd en décembre 2020 et le gain cumulé disparaît à 90 min. **Le critère gelé n’est pas franchi.**

| Prévision H+1 | Déc. 2020 (120 h) | Mai 2021 (96 h) | Ensemble |
|---|---:|---:|---:|
| CUT | 59,316 % | 57,430 % | 58,302 % |
| Prix et volume | 55,534 % | 54,720 % | 55,240 % |
| Quantité OI, 60 min | 56,452 % | 63,899 % | 59,820 % |
| Quantité OI, 90 min | 55,590 % | 56,643 % | 56,132 % |
| Quantité OI, jours permutés | 57,258 % | 57,955 % | 57,547 % |

Précision équilibrée, mêmes heures et seules bougies entièrement passées ; 113 heures TRAIN, logistique fixée avant test, sans réentraînement MONITOR. L’intervalle bootstrap apparié par jour à 95 % du gain contre CUT est **[−3,545 ; +6,679] points** sur l’ensemble. Le score de Brier, qui ne dépend pas du seuil, baisse de 0,24221 à 0,23824. Les chiffres de mai seuls ne constituent pas une confirmation.

Les 36 archives passent le contrôle d’intégrité. Le 22 mai 2021 est exclu intégralement : dix mesures de quantité ont une valeur non positive, incompatible avec le logarithme du protocole. 4 872 doublons strictement identiques sont écartés sur les autres jours. Il n’y a pas d’imputation. Le délai est une hypothèse de disponibilité, pas une heure de réception mesurée. La réserve 2022–2026 reste fermée et aucune donnée par cas n’est publiée.

Rejouer les trois lots `python3 fetch.py ARCHIVES 0` (puis 1 et 2) avec `OPENBLAS_NUM_THREADS=1 python3 replay_cut_prior.py ARCHIVES REFERENCE_CUT`, où la référence CUT pré-2022 est vérifiée par son empreinte dans le script.