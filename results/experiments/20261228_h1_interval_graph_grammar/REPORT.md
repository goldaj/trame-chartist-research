# Graphe d'intersection des bougies — H+1
Protocole : 8ad58fde61c23f087b9bd959bce448d396da9568. 1296 configurations synthétiques exactes, invariances et intersection exhaustive validées. 8750 heures TRAIN contiguës, deux DEV de 1454 heures ; 7 ajustements, 14 évaluations. Pas de nouvelle archive, réserve fermée.
 
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,871 % | 57,089 % | 0 / 0 | 0,000 / 0,000 |
| DEGREE | 54,871 % | 57,089 % | 0 / 0 | 0,000 / 0,000 |
| CLIQUE | 54,671 % | 56,953 % | 3 / 2 | -0,401 / -0,276 |
| RUN | 54,871 % | 57,089 % | 0 / 0 | 0,000 / 0,000 |
| JOINT | 54,871 % | 57,089 % | 0 / 0 | 0,000 / 0,000 |
| ROT | 54,641 % | 57,077 % | 35 / 42 | -0,897 / -0,758 |
| LAG | 54,871 % | 57,089 % | 0 / 0 | 0,000 / 0,000 |

**Conclusion.** DEGREE, RUN, JOINT et LAG reproduisent exactement les décisions LAST dans les deux fenêtres. La rotation change 741/706 symboles JOINT, et le retard 972/917, mais cela ne démontre aucun gain de prévision. CLIQUE dégrade 3 puis 2 prévisions de classe 0 sans réparation (−0,206 et −0,138 point d'exactitude brute). ROT change 35 puis 42 décisions sans amélioration de BA ; 16 réparations contre 19 dégradations puis 21 contre 21. Les probabilités peuvent différer sans changement de décision. Voir agrégats de classe et NLL dans metrics.json. Les intersections sont celles d'enveloppes, non des transactions observées ni de niveaux effectivement visités. Pas de gain transférable, pas de 60 % confirmé ; ne pas retuner. CUT gelé 55,308 % sur d'autres dates, non apparié. 

Reproduction : `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs nommés YYYY-MM.json et SHA-256 du code. Recherche personnelle historique uniquement, pas de données brutes ou de poids publiés.
