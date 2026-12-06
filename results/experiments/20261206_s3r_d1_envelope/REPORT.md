# D1-43 · ENVELOPE : les plages horaires natives ne dépassent pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/ad317ded093d20cadec7386601cc8056e6f1d9c0/research/s3r_d1/PROTOCOL_43_ENVELOPE.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/envelope.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| center | 54.14 % | 0.24794 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| envelope | 54.00 % | 0.24794 |
| lean | 53.85 % | 0.24793 |
| mirror | 53.46 % | 0.24770 |

**54,00 % contre 54,52 %** pour TWIN (−0,53 point ; IC apparié mensuel 95 % −1,72 à +0,74 point). Le témoin à intervalles centrés fait 54,14 % ; le reflet 53,46 %. La version réelle ne bat TWIN qu'une année sur cinq. À noter : le centrage force par construction la position intra-bougie moyenne à zéro ; le reflet inverse son signe. Ces témoins séparent surtout la position finale dans l'enveloppe, pas quatre dimensions indépendantes.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour géométrie, échelle, données invalides et causalité. Une première fixture confondait bougies plates individuellement et fenêtre entière plate ; corrigée avant lecture des données. Deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.envelope --data input --out daily43`. Aucune réserve ni valeur par date publiée.
