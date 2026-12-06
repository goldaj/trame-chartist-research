# D1-37 · TIDELOCK : le régime long ne qualifie pas les signaux courts

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/e470b63e874176284749bf17a1eff6fb29a11a73/research/s3r_d1/PROTOCOL_37_TIDELOCK.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/tidelock.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| absreg | 54.92 % | 0.24716 |
| additive | 54.52 % | 0.24774 |
| anchored | 54.30 % | 0.24709 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| delay | 54.52 % | 0.24631 |
| lean | 53.71 % | 0.24639 |
| tidelock | 54.82 % | 0.24623 |

**54,82 % contre 54,30 %** pour les niveaux longs seuls (+0,52 point ; IC apparié mensuel 95 % −1,41 à +2,42 points). L'interaction gagne quatre années sur cinq contre ce bras mais le témoin sans signe atteint 54,92 %, et la phase ancienne 54,52 %. TWIN sans le contexte long est à 54,52 %. Le Brier ponctuel descend à 0,24623, très proche du témoin à contexte ancien (0,24631). Aucun gain directionnel attribuable selon les critères préannoncés.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour signe du conditionnement, échelle, trou réel et causalité. Deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.tidelock --data input --out daily37`. Aucune prévision individuelle publiée.
