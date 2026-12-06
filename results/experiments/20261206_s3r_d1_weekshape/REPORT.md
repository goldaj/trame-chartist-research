# D1-25 · WEEKSHAPE : la ressemblance du même jour de semaine n'aide pas

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/d0df05efa8c07c7bc4f15bb8758d7808c927f7ba/research/s3r_d1/PROTOCOL_25_WEEKSHAPE.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/weekshape.py). 1 826 clôtures cibles 2017–21, périodes réservées fermées.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| lean | 53.40 % | 0.24793 |
| phase | 51.38 % | 0.24866 |
| twist | 52.52 % | 0.24841 |
| week | 51.24 % | 0.24828 |

L'ajout de l'accord de forme et de signe à j−7 et j−14 donne **51,24 %**, contre **54,52 %** pour TWIN additif (−3,28 points ; IC apparié mensuel 95 % −5,36 à −1,22 points). Le bras frugal remonte à 53,40 %, mais ne rattrape pas TWIN. La version principale ne gagne aucune des cinq années face à TWIN et ne bat pas non plus les deux témoins. Pas de preuve qu'une trajectoire sémantiquement alignée sur le jour de semaine améliore D1 ici.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures d'accord géométrique, signe sous rotation, invariance d'échelle et absence d'effet après l'origine. Deux exécutions reproduisent scores et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.weekshape --data input --out daily25`. Aucun prix ou vecteur par date publié.
