# Transfert H+1 de dominance de rang fixe16

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/c90784a8b36fea426dcda2d6a2a9ca278272cdc0/results/experiments/20261228_h1_signed_magnitude_rank_grammar/PROTOCOL.md), reprise stricte du [J+1](../20261228_d1_signed_magnitude_rank_grammar/REPORT.md), sans modifier la règle ou les témoins. 18 évaluations. 15 625 fixtures, mêmes compteurs que JS J+1 : PAIR≠NET 7 642, PAIR≠MED 2 760, PAIR≠ROT 7 336. 16 fichiers natifs vérifiés SHA256, 8 741 TRAIN et deux fenêtres DEV 1 445 heures.

| Bras | Août–sept. BA % | Nov.–déc. BA % |
|---|---:|---:|
| LAST | 55,017 | 56,962 |
| COUNT | 55,017 | 56,962 |
| NET | 55,017 | 56,962 |
| MAX | 55,017 | 56,962 |
| MED | 55,017 | 56,962 |
| PAIR | 55,017 | 56,962 |
| JOINT | 55,093 | 56,895 |
| ROT | 55,017 | 56,962 |
| LAG | 55,017 | 56,962 |

PAIR vs NET 484/386 tokens distincts, vs MED 219/217, ROT 845/775, LAG 215/203. Aucun cas sans signes opposés. **Sept bras enrichis exactement LAST sur l'ensemble des 2 890 origines** (COUNT, NET, MAX, MED, PAIR, ROT, LAG), malgré information supplémentaire dans le token. JOINT modifie 3 décisions dans chaque fenêtre (+1 nette puis −1), bornes descriptives −0,128 et −0,270 pp. Cette famille n'augmente pas la décision directionnelle, le parseur séquentiel testé indépendamment ne le fait pas non plus.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018-H1-Q1Q2> <Q3> <Q4> <2019-four-months>`, Python/NumPy un thread CPU. Pas de prix ni poids publiés; métriques agrégées. Pas d'archive nouvelle, pas de première réception réellement démontrée, pas de 60 % confirmé, CUT non apparié. Réserve 2022–26 fermée.
