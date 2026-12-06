# D1-36 · RELICCHECK : le meilleur score brut ne passe pas les contrôles

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/74853cda064595bc7c802ea2f5e4b5c8d964d1d7/research/s3r_d1/PROTOCOL_36_RELICCHECK.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/reliccheck.py). 1 826 clôtures cibles 2017–21 ; alignement et vecteurs de TWIN et de RELIC 30/90 reproduits exactement, réserves intactes.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| level | 53.83 % | 0.24717 |
| perm | 52.44 % | 0.24789 |
| relic | 55.23 % | 0.24652 |
| roll | 52.91 % | 0.24762 |

**55,23 % contre 54,52 %** pour TWIN additif (+0,71 point ; IC apparié mensuel 95 % −1,69 à +2,93 points ; 2/5 années gagnantes). La permutation fixe et la rotation variable abaissent le score à **52,44 % et 52,91 %**. Les intervalles descriptifs face à ces témoins sont positifs, mais les bornes corrigées recouvrent zéro et chacune n'est battue que dans trois années sur cinq. L'ordre des extrema mérite d'être conservé comme hypothèse, pas comme amélioration établie. Le meilleur Brier ponctuel n'est pas une confirmation.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour conservation des extrêmes et du terminal sous transformations non affines, échelle, trou réel et causalité hérités. Deux exécutions identiques. Rejouer RELIC-35 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.reliccheck --data input --out daily36`. Aucune prévision individuelle publiée.
