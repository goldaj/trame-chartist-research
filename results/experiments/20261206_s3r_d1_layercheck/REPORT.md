# D1-30 · LAYERCHECK : le Brier des 120 jours n'est pas robuste

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/25737b6e43d5e34a41a10d902e7c5c6079fc81a9/research/s3r_d1/PROTOCOL_30_LAYERCHECK.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/layercheck.py). 1 826 clôtures cibles 2017–21 ; prévisions de TWIN et LAYERS 120 jours reproduites bit à bit.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| delay | 53.53 % | 0.24714 |
| layercheck | 54.30 % | 0.24709 |
| short | 54.07 % | 0.24742 |

Brier **0,24709 contre 0,24774** pour TWIN, baisse descriptive de 0,26 %. La différence de Brier (TWIN moins LAYERCHECK) est +0,000650 ; IC mensuel 95 % −0,000651 à +0,001792, seules 2/5 années gagnantes. Le témoin à 120 jours décalé dans le passé atteint déjà 0,24714 ; le dernier intervalle long n'a pas d'avantage robuste face aux fenêtres décalée et courte. Précision **54,30 % contre 54,52 %** pour TWIN. Aucun critère ne passe, aucune amélioration directionnelle, résultat déjà exploratoire.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures d'échelle, causalité et trous de LAYERS. Deux exécutions identiques. Rejouer d'abord LAYERS-29, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.layercheck --data input --out daily30`. Aucune réserve ni prédiction par date publiée.
