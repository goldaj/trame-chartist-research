# D1-35 · RELIC : l’âge des extrêmes atteint 55,23 %, sans gain établi

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/57e2297e07634ad12d6ac6014e2bbce391b314a1/research/s3r_d1/PROTOCOL_35_RELIC.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/relic.py). 1 826 clôtures cibles 2017–21 ; mêmes TWIN et seuils, aucune réserve ouverte.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| lean | 53.22 % | 0.24721 |
| level | 53.83 % | 0.24717 |
| relic | 55.23 % | 0.24652 |
| reverse | 55.05 % | 0.24652 |

**55,23 % contre 54,52 %** pour TWIN additif (+0,71 point ; IC apparié mensuel 95 % −1,69 à +2,93 points), mais deux années meilleures sur cinq seulement. L'inversion rend 55,05 % et les niveaux seuls 53,83 %. Le bras à 30 jours seul tombe à 53,22 %. Le Brier ponctuel descend de 0,24774 à 0,24652 (−0,49 %), sans preuve indépendante.

**Limite du témoin :** à extrema uniques, l'inversion change seulement le signe de l'écart d'âge et remplace l'âge moyen normalisé par son complément. Un Ridge avec intercept peut apprendre la transformation inverse. Les égalités et leur règle de départage séparent partiellement les deux bras, mais ce témoin ne suffit pas pour attribuer le résultat à la chronologie. À retester avec une permutation non affine qui laisse le dernier jour et les niveaux intacts. Le meilleur point brut n'est pas une nouvelle référence.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour nouveaux records, égalités, échelle, trou temporel et causalité. Deux exécutions identiques. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.relic --data input --out daily35`. Aucune prévision individuelle publiée.
