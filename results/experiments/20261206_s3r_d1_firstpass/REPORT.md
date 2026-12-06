# D1-38 · FIRSTPASS : la première sortie de bande ne bat pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/54cc69939396b51659be8ca0dbdc14e39b76a7f5/research/s3r_d1/PROTOCOL_38_FIRSTPASS.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/firstpass.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| firstpass | 53.17 % | 0.24786 |
| lean | 54.40 % | 0.24771 |
| reverse | 52.81 % | 0.24743 |
| rich | 52.43 % | 0.24795 |
| shift | 53.24 % | 0.24808 |

**53,17 % contre 54,52 %** pour TWIN (−1,35 point ; IC apparié mensuel 95 % −2,74 à −0,08 point). La première sortie et le retour ne font pas mieux que le témoin circulairement décalé à 53,24 %. Le bras frugal à 54,40 % limite la perte, tandis que l'ajout de la seconde largeur de bande ramène à 52,43 %. Aucun gain sur l'objectif directionnel.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour franchissement, retour, absence, échelle et connaissance de la barrière avant la séance. Deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.firstpass --data input --out daily38`. Aucune prévision individuelle publiée.
