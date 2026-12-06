# D1-40 · TAIL-D1 : quatre champs restituent une partie du score perdu

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/6d68121c105c425cb261a7b464df3d3f8616c3c8/research/s3r_d1/PROTOCOL_40_TAIL_D1.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/tail_d1.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| early | 53.71 % | 0.24770 |
| hours3 | 51.17 % | 0.24865 |
| lean | 54.37 % | 0.24773 |
| restore | 53.14 % | 0.24839 |
| rotation | 53.87 % | 0.24768 |
| tail | 54.08 % | 0.24767 |

**À entrées complètes**, l'ajout des quatre champs donne **54,08 % contre 54,52 %** pour TWIN, sans avantage attribuable. Le témoin à segment précédent fait 53,71 %, celui qui change la dernière heure du segment 53,87 %. **Après censure**, réintroduire quatre champs de fin de journée fait passer de **51,17 % à 53,14 %** (+1,97 point ; intervalle mensuel descriptif 95 % +0,79 à +3,11 points). Cela restitue environ 59 % de la perte face à TWIN complet, mais ces champs ne sont connus qu'à la clôture. Ce n'est pas un gain au-delà de TWIN ni une amélioration de la prévision précoce.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour échelle, conservation sous rotation et causalité ; deux exécutions identiques, TWIN et censure trois heures égaux bit à bit avec D1-39. Un premier assemblage avait placé le calcul d'intervalle dans l'encodeur et a échoué avant lecture de la série ; correction sans modifier le protocole. Rejouer CENSOR-D1-39, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.tail_d1 --data input --out daily40`. Aucune réserve ni valeur par date publiée.
