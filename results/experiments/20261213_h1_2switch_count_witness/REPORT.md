# H1 · L’activité simple n’identifie qu’une partie des doubles bascules

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu : `python check.py BTCUSDT-trades-2021-11-{01,08,22}.zip` sous shell compatible avec l’expansion, CHECKSUM adjacents. Une seconde n’est incluse qu’avec un signe précédent par ID. Ajustement des fréquences le 1er ; 8 et 22 jamais utilisés pour l’ajustement.

| Jour | Secondes | Constant | Nombre seulement | Nombre + mixte | + part du signe opposé |
|---|---:|---:|---:|---:|---:|
| 1 nov. (TRAIN) | 86005 | 50.00 % | 67.45 % | 77.72 % | 77.72 % |
| 8 nov. | 86340 | 50.00 % | 61.31 % | 73.57 % | 73.57 % |
| 22 nov. | 86191 | 50.00 % | 64.93 % | 75.43 % | 75.43 % |

Précision équilibrée pour un **événement interne à la seconde déjà close**, pas pour la direction BTC. La part du signe opposé ne change pas la décision agrégée ; Brier baisse de 0,03887 à 0,03831 le 8 et de 0,05546 à 0,05472 le 22. Le témoin sans ordre bénéficie déjà de la présence des deux signes ; ce seul état ne peut néanmoins certifier le seuil dans les secondes mixtes. Le [rejeu par ordre partiel milliseconde](../20261213_h1_ms_hierarchy_replicate/REPORT.md) y laisse seulement **43** et **34** indécisions, sans erreur contre ID dans les cas certifiés. Cette comparaison justifie un bras explicite de cadence et de mixité dans un futur essai prédictif ; elle ne permet d’attribuer ni latence réplicable ni amélioration CUT. Aucun score H+1 ni réserve.