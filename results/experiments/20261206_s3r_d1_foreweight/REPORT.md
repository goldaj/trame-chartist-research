# D1-31 · FOREWEIGHT : privilégier l'historique récent ne bat pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/45e4dc8220c38c8b09306c8337372ec1df65ddf8/research/s3r_d1/PROTOCOL_31_FOREWEIGHT.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/foreweight.py). 1 826 clôtures cibles 2017–21 ; mêmes entrées TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| half180 | 51.75 % | 0.25128 |
| half365 | 52.28 % | 0.24857 |
| half730 | 52.10 % | 0.24747 |
| perm | 52.21 % | 0.24691 |
| recent | 51.17 % | 0.24966 |

**52,28 % contre 54,52 %** pour TWIN uniforme (−2,24 points ; IC apparié mensuel 95 % −5,06 à +0,69 points). La demi-vie d'un an et ses poids permutés donnent presque le même score. La coupure à taille effective comparable fait 51,17 %, sans gain significatif de l'exponentielle face à ce témoin. Aucune des trois demi-vies ne bat l'historique uniforme. Taille effective à demi-vie de 365 jours selon le pli : 984, 1018, 1036, 1044, 1049 observations. Les années anciennes restent utiles à ce décodeur sur ce test ; cela ne prouve pas qu'elles le seraient partout.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour Ridge uniformément pondéré, échelle des poids, taille effective, demi-vie et invariance des sorties aux cibles SCORE. Deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.foreweight --data input --out daily31`. Aucun prix ou vecteur par date publié.
