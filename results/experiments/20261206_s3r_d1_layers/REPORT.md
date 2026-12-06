# D1-29 · LAYERS : les niveaux pluri-mensuels aident éventuellement la calibration, pas la direction

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/970c16eb147f81d69cf9209e749a26d22fdd5068/research/s3r_d1/PROTOCOL_29_LAYERS.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/layers.py). Cohorte inchangée de 1 826 clôtures cibles 2017–21 ; mêmes seuils, jours et décodeur ; aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| delay | 53.47 % | 0.24741 |
| layers | 53.80 % | 0.24767 |
| lean | 54.30 % | 0.24709 |
| short | 53.61 % | 0.24742 |

**53,80 % contre 54,52 %** pour TWIN additif (−0,72 point ; IC apparié mensuel 95 % −3,14 à +1,78 point). Les étages longs ne surpassent TWIN qu'une année sur cinq ; aucun contraste ne franchit le seuil. Le bras 120 jours seul réalise **54,30 %**, avec Brier 0,24709 contre 0,24774 pour TWIN, soit une réduction descriptive de 0,26 % : à contrôler séparément, ce n'est pas une amélioration démontrée ni une hausse de précision directionnelle.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures de couverture, niveaux plats, changement d'échelle et causalité ; deux exécutions donnent les mêmes agrégats et sorties privées. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.layers --data input --out daily29`. Aucun prix ou vecteur par date publié.
