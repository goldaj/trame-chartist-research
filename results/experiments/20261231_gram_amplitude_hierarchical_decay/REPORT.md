# J+1 · Lissage hiérarchique de l'amplitude : gains sur cellules rares, mais la fréquence globale reste difficile à battre

Préenregistré à `d5936b566d2e0df4e3f4a01c81e160db59968f67`. **Correction avant interprétation** : premier script lisait la première suite de chiffres du nom SHR5/20-DECAY30/90, donc employait par erreur N=5/20. Les résultats bruts sont conservés dans `metrics_invalid_budget.json` et ne sont ni comptés ni interprétés comme bras du protocole. `check_fixed.js` prend uniquement le dernier nombre et impose N=30/90. Deux exécutions corrigées identiques, 24/24 parents FREQ et CTX reproduits exactement, 48 scores dont 24 nouveaux, 116 préfixes, 48 troncatures et perturbations de la réponse actuelle. Fixtures tau nul, cellule vide et convexité. Aucun ajustement d'hyperparamètre après le premier essai.

| Fenêtre | Bras | Brier | Logloss | Amplitude exacte % | Conjoint % | Borne gain Brier / FREQ | Borne / CTX |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015–2015 | FREQ-DECAY30 | 0.183395 | 1.594870 | 21.096 | 9.315 | — | — |
| 2015–2015 | CTX-DECAY30 | 0.192021 | 1.702784 | 22.192 | 10.137 | -0.011570 | — |
| 2015–2015 | SHR5-DECAY30 | 0.187462 | 1.643495 | 22.192 | 10.411 | -0.006018 | 0.003312 |
| 2015–2015 | SHR20-DECAY30 | 0.184690 | 1.610286 | 20.000 | 9.315 | -0.002331 | 0.005170 |
| 2015–2015 | FREQ-DECAY90 | 0.185360 | 1.585032 | 21.918 | 9.589 | — | — |
| 2015–2015 | CTX-DECAY90 | 0.190673 | 1.656339 | 20.548 | 7.945 | -0.008933 | — |
| 2015–2015 | SHR5-DECAY90 | 0.189083 | 1.632062 | 20.274 | 8.219 | -0.006668 | 0.000753 |
| 2015–2015 | SHR20-DECAY90 | 0.187351 | 1.608399 | 16.164 | 6.849 | -0.003901 | 0.001261 |
| 2016–2016 | FREQ-DECAY30 | 0.163959 | 1.469396 | 32.787 | 15.847 | — | — |
| 2016–2016 | CTX-DECAY30 | 0.168615 | 1.538848 | 32.514 | 14.754 | -0.008113 | — |
| 2016–2016 | SHR5-DECAY30 | 0.164856 | 1.493111 | 32.514 | 15.027 | -0.003444 | 0.002334 |
| 2016–2016 | SHR20-DECAY30 | 0.163553 | 1.472671 | 33.607 | 16.120 | -0.001059 | 0.002606 |
| 2016–2016 | FREQ-DECAY90 | 0.169612 | 1.473568 | 34.153 | 17.213 | — | — |
| 2016–2016 | CTX-DECAY90 | 0.165156 | 1.487741 | 35.792 | 16.120 | -0.000250 | — |
| 2016–2016 | SHR5-DECAY90 | 0.164193 | 1.470605 | 36.339 | 17.213 | 0.001501 | -0.000026 |
| 2016–2016 | SHR20-DECAY90 | 0.164656 | 1.461446 | 37.432 | 18.306 | 0.002033 | -0.001558 |
| 2017–2017 | FREQ-DECAY30 | 0.196410 | 1.587764 | 31.507 | 17.808 | — | — |
| 2017–2017 | CTX-DECAY30 | 0.200627 | 1.639509 | 28.767 | 15.616 | -0.008941 | — |
| 2017–2017 | SHR5-DECAY30 | 0.196680 | 1.595304 | 30.411 | 16.986 | -0.003749 | 0.002613 |
| 2017–2017 | SHR20-DECAY30 | 0.195212 | 1.579683 | 30.411 | 16.438 | -0.000915 | 0.002651 |
| 2017–2017 | FREQ-DECAY90 | 0.199485 | 1.574891 | 30.959 | 18.356 | — | — |
| 2017–2017 | CTX-DECAY90 | 0.201622 | 1.618200 | 30.959 | 17.808 | -0.006436 | — |
| 2017–2017 | SHR5-DECAY90 | 0.200191 | 1.596877 | 31.781 | 18.356 | -0.004450 | 0.000758 |
| 2017–2017 | SHR20-DECAY90 | 0.198999 | 1.579298 | 30.959 | 18.356 | -0.002075 | 0.000894 |
| 2018–2018 | FREQ-DECAY30 | 0.181142 | 1.516392 | 35.616 | 20.548 | — | — |
| 2018–2018 | CTX-DECAY30 | 0.188334 | 1.586701 | 33.425 | 20.548 | -0.009884 | — |
| 2018–2018 | SHR5-DECAY30 | 0.183804 | 1.539736 | 36.164 | 21.644 | -0.004641 | 0.003433 |
| 2018–2018 | SHR20-DECAY30 | 0.181524 | 1.518385 | 35.068 | 20.822 | -0.001569 | 0.005036 |
| 2018–2018 | FREQ-DECAY90 | 0.187519 | 1.525057 | 32.329 | 18.082 | — | — |
| 2018–2018 | CTX-DECAY90 | 0.187080 | 1.555669 | 33.973 | 20.548 | -0.003493 | — |
| 2018–2018 | SHR5-DECAY90 | 0.185727 | 1.535368 | 34.247 | 20.548 | -0.001586 | 0.000668 |
| 2018–2018 | SHR20-DECAY90 | 0.185162 | 1.522329 | 33.973 | 19.178 | -0.000366 | 0.000346 |
| 2019–2019 | FREQ-DECAY30 | 0.188766 | 1.627353 | 24.932 | 11.233 | — | — |
| 2019–2019 | CTX-DECAY30 | 0.196908 | 1.707616 | 21.370 | 10.685 | -0.012048 | — |
| 2019–2019 | SHR5-DECAY30 | 0.192256 | 1.658362 | 22.192 | 10.137 | -0.006325 | 0.003317 |
| 2019–2019 | SHR20-DECAY30 | 0.189689 | 1.633751 | 22.740 | 10.137 | -0.002529 | 0.004492 |
| 2019–2019 | FREQ-DECAY90 | 0.191838 | 1.607940 | 23.562 | 10.411 | — | — |
| 2019–2019 | CTX-DECAY90 | 0.195200 | 1.660789 | 24.110 | 11.507 | -0.008834 | — |
| 2019–2019 | SHR5-DECAY90 | 0.193321 | 1.638700 | 23.562 | 11.233 | -0.006145 | 0.000909 |
| 2019–2019 | SHR20-DECAY90 | 0.191702 | 1.619283 | 22.740 | 10.959 | -0.003064 | 0.001050 |
| 2020–2021 | FREQ-DECAY30 | 0.188414 | 1.630540 | 26.265 | 15.185 | — | — |
| 2020–2021 | CTX-DECAY30 | 0.195839 | 1.683394 | 23.529 | 13.680 | -0.009762 | — |
| 2020–2021 | SHR5-DECAY30 | 0.191441 | 1.640732 | 24.487 | 14.364 | -0.004624 | 0.003623 |
| 2020–2021 | SHR20-DECAY30 | 0.189035 | 1.624049 | 26.265 | 14.501 | -0.001521 | 0.005336 |
| 2020–2021 | FREQ-DECAY90 | 0.186916 | 1.598106 | 25.308 | 13.817 | — | — |
| 2020–2021 | CTX-DECAY90 | 0.191115 | 1.640413 | 23.940 | 13.817 | -0.006220 | — |
| 2020–2021 | SHR5-DECAY90 | 0.189598 | 1.622221 | 24.350 | 13.953 | -0.004260 | 0.001053 |
| 2020–2021 | SHR20-DECAY90 | 0.188102 | 1.605705 | 26.129 | 15.458 | -0.002269 | 0.002028 |

**22/24** lissages améliorent le contexte seul en borne Brier. Mais seulement **2/24** battent FREQ en borne, tous deux en 2016 à N90, et **0/24** battent FREQ et CTX simultanément. Récent N90 : CTX .191115 → SHR20 .188102 (borne +.002028), fréquence .186916 (borne du lissage vs fréquence −.002269). Le conjoint ponctuel passe de 13,817 à 15,458 %, sans borne appariée; la distribution globale reste plus fiable en Brier. Cela soutient un problème de variance du décodeur conditionnel, pas une nouvelle information robuste. La masse EMA n'est pas un nombre d'observations indépendantes. Direction LAST constante (57,362 % récent); aucun résultat à 60 % confirmé. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code corrigé](check_fixed.js) · [Agrégats corrigés](metrics.json) · [Diagnostic invalide conservé](metrics_invalid_budget.json).
