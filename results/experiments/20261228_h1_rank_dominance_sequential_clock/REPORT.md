# Horloge séquentielle de rang H+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/f5d135ee43cf52b6705639271e2a8a2e3c6f59a2/results/experiments/20261228_h1_rank_dominance_sequential_clock/PROTOCOL.md), qualifié précédemment sous nul exact [diagnostic](../../../research/glass_ceiling/20261228_rank_dominance_sequential_clock/REPORT.md). 18 évaluations, 10 657 mots synthétiques, 231 192 tests de préfixe, réflexion et conservation de longueur. 16 fichiers natifs vérifiés SHA256, 8 741 TRAIN H1 2018, deux fenêtres DEV 1 445 heures en 2019. Première exécution a échoué avant résultat final (calcul booléen NumPy) ; conversion explicite en entiers, mêmes règles/protocole, reprise réussie. 

| Bras | Août–sept. BA % | Nov.–déc. BA % |
|---|---:|---:|
| LAST | 55,017 | 56,962 |
| FIX8 | 55,017 | 56,962 |
| ROLL8 | 55,017 | 56,962 |
| AGE20 | 55,017 | 56,962 |
| AGE10 | 55,017 | 56,962 |
| DYN20 | 55,017 | 56,962 |
| DYN10 | 55,017 | 56,962 |
| JOINT20 | 55,083 | 56,752 |
| LAG20 | 55,017 | 56,962 |

| Fenêtre | Fermetures DYN20 / DYN10 / FIX8 | Atteint seuil DYN20 / DYN10 (incl. cap) | Fermetures sans p valide DYN20 / DYN10 / FIX8 | DYN20 ≠ FIX8 / ROLL8 / LAG20 |
|---|---|---|---|---|
| 2019AugSep | 196 / 184 / 180 | 55 / 26 | 10 / 7 / 10 | 431 / 415 / 108 |
| 2019NovDec | 192 / 183 / 180 | 46 / 16 | 11 / 10 / 8 | 374 / 449 / 109 |

**Sept bras enrichis avec exactement la même décision que LAST sur les 2 890 origines** malgré changement des frontières et des tokens, dont ROLL8, AGE20/10, DYN20/10. JOINT20 seul change la décision (19 puis31), +1 et −3 correctes nettes, bornes descriptives −0,443 / −0,845 pp. Les p combinatoires donnent un déclencheur déterministe, non un test statistique de marché, et les ouvertures sont suivies sans flush. Le contrôle FIX8 partage le contenu PAIR mais pas les instants ; ROLL8 actualise à chaque heure. Les fermetures sans p valide incluent manque de deux signes, zéro ou égalités selon protocole. Aucun autre seuil testé.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018-H1-Q1Q2> <Q3> <Q4> <2019-four-months>`, Python/NumPy un thread CPU. Pas de prix ni poids publiés; métriques agrégées. Pas d'archive nouvelle, pas de première réception réellement démontrée, pas de 60 % confirmé, CUT non apparié. Réserve 2022–26 fermée.
