# D1-33 · MIRRORDAY : le signe est utile, mais la symétrie n'améliore pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/94f1058448c7adb5d971bcd0c320f4c642390a3f/research/s3r_d1/PROTOCOL_33_MIRRORDAY.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/mirrorday.py). 1 826 clôtures cibles 2017–21 ; mêmes observations, mêmes seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| free | 53.43 % | 0.24700 |
| lean | 53.97 % | 0.24757 |
| mirrorday | 54.28 % | 0.24689 |
| unsigned | 49.29 % | 0.24895 |

**54,28 % contre 54,52 %** pour TWIN (−0,24 point ; IC apparié mensuel 95 % −2,61 à +2,16 points ; 3/5 années gagnantes). La symétrie bat le témoin sans signe (**49,29 %**) sur tous les plis, et ce contraste seul franchit le seuil corrigé. Elle ne bat pas de façon robuste le Ridge enrichi libre (**53,43 %**) ni TWIN. Brier ponctuellement meilleur (0,24689 contre 0,24774), non qualifié comme gain indépendant. Ne pas faire passer l'utilité du signe pour un avantage de la contrainte miroir.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures sur prix réfléchis, échelle brute, invariants, symétrie exacte autour du prior et causalité. Deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.mirrorday --data input --out daily33`. Aucune prévision individuelle publiée.
