# D1-700 · RESIDUALPLACEBO

Décaler artificiellement les réponses d'apprentissage bat le Ridge naturel dans **3 cas sur 8 en score brut**, jusqu'à **+1,315 point**. Aucun de ces huit témoins ne bat TWIN en direction, et aucun n'a de borne basse corrigée positive contre le Ridge naturel. Le Brier est plus faible que TWIN pour deux placebos, sans gain de direction. Sur ce lot, battre un décodeur mal adapté ou améliorer un indicateur secondaire n'est donc pas une preuve d'une bonne grammaire.

| Décalage TRAIN (positions) | Exactitude équilibrée | Δ vs Ridge naturel (points) | Borne basse simultanée (points) | Brier |
|---:|---:|---:|---:|---:|
| 7 | 51,630 % | -0,746 | -3,777 | 0,252043 |
| 14 | 50,375 % | -2,000 | -4,725 | 0,253457 |
| 21 | 53,156 % | 0,780 | -2,155 | 0,247874 |
| 28 | 51,859 % | -0,517 | -3,312 | 0,248584 |
| 35 | 51,809 % | -0,567 | -3,576 | 0,248690 |
| 42 | 53,555 % | 1,179 | -1,559 | 0,247702 |
| 49 | 53,691 % | 1,315 | -1,514 | 0,247529 |
| 56 | 51,793 % | -0,583 | -3,591 | 0,248804 |

Ridge naturel **52,376 %**, Brier 0,248123, directions exactement reproduites depuis D1-699. TWIN **54,521 %**, Brier 0,247736. Les témoins utilisent les mêmes entrées et mois, avec seulement une rotation des résidus déjà connus, et ne modifient pas les cibles évaluées. Les huit décalages peuvent conserver des dépendances temporelles ; ce n'est pas un test de permutation général. Pas de sélection de placebo.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/residualplacebo_d1.py) · [Métriques](metrics.json), avec 1 826 origines dont 1 706 ajustées, corrections et dégradations complètes, empreintes et repli TWIN. Exécuter d'abord [D1-699](../20261209_s3r_d1_reflectmix/REPORT.md), puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.residualplacebo_d1 daily700/a`, puis `b`. Deux lectures exactes (0,59/0,57 s). Réserve fermée.
