# PRODUCTBANK : la pénalité explique les 244 changements du témoin dupliqué

Sur les **1 826 mêmes jours** Bitstamp BTC/USD 2017–21, les origines, cibles et seuils concordent avec le paquet PRODUCTBANK. Les trois bras historiques sont reproduits. Le seul changement dans le témoin corrigé de largeur 119 est l’échelle de chaque groupe de copies, **appliquée après** la normalisation TRAIN.

| Bras | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN 14 champs | 54,521 % | .247736 | — |
| 119 champs, copies à poids inchangé | 52,792 % | .247554 | 108 / 136 |
| 119 champs, copies à pénalité équivalente | 54,521 % | .247736 | **0 / 0** |
| 119 champs, produits bruts | 53,835 % | .247462 | 250 / 260 |
| 119 champs, produits projetés hors espace linéaire TRAIN | 53,300 % | .247565 | 270 / 291 |

Pourquoi : si une colonne normalisée est recopiée k fois, un coefficient total b est réalisable avec k coefficients b/k. Leur pénalité vaut b²/k et non b². Multiplier chaque copie par 1/√k donne des coefficients b/√k, dont la somme des carrés est exactement b². Sous cette correction **les 244 changements disparaissent**, avec écart maximal de probabilité 1,23×10⁻¹⁵. Une comparaison à un témoin « de même largeur » mais non corrigé mélange donc largeur et effet de la régularisation. Le contrôle arithmétique seule ne prouve pas qu'une représentation riche améliore ou dégrade toujours le signal.

Les produits bruts restent sous TWIN de 0,686 point, IC mensuel apparié [−2,905 ; +1,642] points. La projection hors espace linéaire TRAIN ne rétablit pas un gain : −1,220 point, IC [−3,453 ; +1,038]. Elle conserve un Brier légèrement meilleur que TWIN sans améliorer la décision au seuil fixe. Écart de projection normalisé < 1,3×10⁻¹⁵. La projection change également la pénalité effective du bloc : ne pas généraliser à d'autres décodeurs. Pour les prochains essais, valider l'équivalence du témoin par décisions et probabilités avant de discuter d'un effet de capacité.

[Protocole avant relecture](./PROTOCOL.md), [code](./check.py), [agrégats et empreintes](./metrics.json). Rejeu depuis la racine à inputs et archive PRODUCTBANK épinglés : `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python results/experiments/20261213_d1_productbank_matched_penalty/check.py`. Contrôle de minuit exécuté, aucune réserve ni prévision par date publiée.
