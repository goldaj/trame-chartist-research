# BTC J+1 : la phase horaire n’apporte pas de gain

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur les **1 461 jours** appariés de 2018 à 2021, la phase horaire réelle descend à **51,38 %** de précision équilibrée contre **54,01 %** pour TWIN, **52,66 %** pour les seules amplitudes harmoniques et **53,11 %** pour la rotation aléatoire de l’origine horaire. Le test ne valide ni une contribution de la phase, ni même celle de l’amplitude harmonique ajoutée au repère simple.

| Année | TWIN | Simple | Amplitudes | Phase réelle | Phase tournée |
|---|---:|---:|---:|---:|---:|
| 2018 | 49,92 % | 47,76 % | 47,52 % | 47,88 % | 47,87 % |
| 2019 | 52,50 % | 51,72 % | 50,89 % | 49,74 % | 52,55 % |
| 2020 | 56,65 % | 57,71 % | 55,68 % | 53,83 % | 56,31 % |
| 2021 | 55,70 % | 56,25 % | 55,44 % | 53,22 % | 54,84 % |
| Ensemble | 54,01 % | 53,60 % | 52,66 % | 51,38 % | 53,11 % |

La phase réelle change **232 décisions** : 98 corrections et 134 nouvelles erreurs. Les bornes inférieures unilatérales à 95 % du gain apparié sont **−4,20 points** contre TWIN et **−2,64 points** contre les amplitudes seules (4 096 tirages de blocs de 14 jours par année). Ajouter le placement horaire ne mérite pas une nouvelle optimisation sur ce lot.

Mêmes dates de coupure annuelles et 24 incréments horaires terminés au plus tard une minute avant l'origine. Vérification numérique que les rotations préservent les magnitudes par jour et par canal. Distinguer une hypothèse négative ici d’une impossibilité de prédire par toutes les représentations rythmiques. Aucun accès à la réserve 2022–2026 et aucun cas individuel publié.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <racine cache pré-2022>`.
