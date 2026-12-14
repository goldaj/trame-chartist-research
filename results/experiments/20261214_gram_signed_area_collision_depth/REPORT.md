# GRAM — pas de collision de signe jusqu’à douze événements

Le [test court](../20261214_gram_signed_area_first_passage/REPORT.md) est reproduit exactement (7 040 préfixes émis dans 2 272 groupes jusqu’à huit pas). Étendu à douze pas, le test trouve **1 062 536 préfixes émis dans 20 560 groupes**, sans aucun groupe à deux signes. Groupes définis par durée, histogramme des quatre pas, premier et dernier pas et nombre de changements d'axe. On arrête chaque branche à son premier passage, donc aucun suffixe artificiel n’augmente le nombre de préfixes.

| Longueur | Préfixes émis à cette longueur | Groupes | Signe opposé dans un groupe |
|---|---:|---:|---:|
| ≤8 | 7 040 | 2 272 | 0 |
| 9 | 27 624 | 2 704 | 0 |
| 10 | 55 320 | 2 960 | 0 |
| 11 | 330 960 | 6 240 | 0 |
| 12 | 641 592 | 6 384 | 0 |

Conclusion limitée à l'alphabet, au seuil 4 et au maximum de 12 pas : au temps d’émission, le signe ne contient ici aucune distinction supplémentaire au-delà du témoin simple. Ce résultat ne montre ni que le témoin sait prévoir la **date** d’une émission, ni que la propriété est générale. Pas de passage en backtest marché pour ce signe seul. Les contrôles de conservation à chaque profondeur, d’unicité et de reprise du test court passent.

`python signed_area_collision_depth.py` reproduit le recensement. Aucune valeur de marché, aucune réserve, aucun score directionnel.
