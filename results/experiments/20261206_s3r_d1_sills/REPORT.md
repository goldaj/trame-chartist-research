# D1-42 · SILLS : la cassure du territoire de la veille ne bat pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/79f146784af2840e309494b44d0b94e1807d33cb/research/s3r_d1/PROTOCOL_42_SILLS.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/sills.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| delay | 52.91 % | 0.24760 |
| lean | 52.68 % | 0.24784 |
| sills | 53.35 % | 0.24794 |
| turned | 53.24 % | 0.24787 |

**53,35 % contre 54,52 %** pour TWIN (−1,17 point ; IC apparié mensuel 95 % −2,34 à −0,04 point). Déplacer les rendements dans le jour en conservant la clôture fait 53,24 % ; remplacer la plage par l'avant-veille fait 52,91 %. Les deux intervalles face aux témoins recouvrent zéro, et une seule année bat TWIN. Aucun élément ne permet de promouvoir cette version du premier franchissement.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour dépassement, retour inclusif, plage plate, échelle et causalité ; deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.sills --data input --out daily42`. Aucune réserve ni valeur par date publiée.
