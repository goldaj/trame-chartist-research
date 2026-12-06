# D1-45 · MAGNITUDE-D1 : le rendement continu calibré ne bat pas le signe direct

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/11ecbeef69d96395d4540007aa7a8fbd545f91a9/research/s3r_d1/PROTOCOL_45_MAGNITUDE_D1.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/magnitude_d1.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils ; aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| binaryshort | 50.93 % | 0.24839 |
| magnitude | 50.04 % | 0.24974 |
| perm | 50.20 % | 0.24943 |
| ridge | 54.52 % | 0.24774 |
| wide | 49.34 % | 0.25227 |

**50,04 % contre 54,52 %** pour TWIN Ridge complet (−4,48 points ; IC apparié mensuel 95 % −7,04 à −1,76 points). Le binaire à fit raccourci fait déjà 50,93 %, montrant qu'une partie de cet écart peut provenir de la taille temporelle du fit. L'approche continue ne le bat que deux années sur cinq. L'amplitude permutée fait 50,20 %, donc rien n'attribue ici un avantage à la bonne amplitude. Tronquer à ±3 fait 49,34 %. Ni changement du label de notation, ni amélioration observée.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour plat, monotonie, chronologie et invariance aux labels SCORE ; deux exécutions identiques, TWIN complet égal bit à bit à D1-40. Rejouer TAIL-D1-40, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.magnitude_d1 --data input --out daily45`. Aucune réserve ni valeur par date publiée.
