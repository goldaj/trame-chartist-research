# H+1 : modèle séparé ou composite sur les excursions ouvertes

8329 heures WARM, 8358/8759 heures MONITOR couvertes ; repli CUT ailleurs. Après chaque rupture de calendrier ou de données, écarter 48 h communes pour ne pas comparer un âge fraîchement censuré à un âge complet. Aucun seuil appris sur MONITOR.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 |
| rolling | 53.698 % | 191 / 201 | 0.24794 | -0.56 |
| separate | 53.283 % | 325 / 372 | 0.24858 | -1.07 |
| joint | 53.356 % | 316 / 357 | 0.24852 | -0.94 |
| lag24 | 53.217 % | 312 / 365 | 0.24856 | -1.10 |

L'état ouvert évite d'attendre un token final peu fréquent mais dépend toujours de la définition cumulative des signes. Il s’agit du niveau d’une marche de signes, pas d’une excursion continue de prix. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
