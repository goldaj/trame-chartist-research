# GRAM · Deux voix qui se contredisent sauf dans une direction

Chaque signe agit par un cisaillement d'un axe ; les heures paires et impaires accumulent deux transformations. Si les composer dans un ordre ou l'autre donne des résultats différents, le rang de leur différence dit s'il reste une droite d’états sur laquelle l’ordre est invisible. Ce rang 1 est l’événement testé, par opposition à une différence visible sur tout état non nul (rang 2).

| Calcul | Modulo 3 | Modulo 5 |
|---|---:|---:|
| Couples de matrices de déterminant un | 576 | 14 400 |
| Couples à différence de rang 1 | 0 | 1 440 |
| Mots à coupe de rang 1 (sur 59 049) | 0 | 6 606 |
| Mots à coupe pour n’importe quel désaccord | 55 504 | 56 608 |
| Bord déplacé vers plus tard, rang 1 contre désaccord | 0 | 6 530 |

Modulo 3, le rang 1 est **impossible**, pas juste rare sur les séries. L’extension séparée modulo 5 confirme que la frontière peut exister et se distingue principalement par un retard parmi les mots qui la déclenchent. Ce changement de corps est une exploration géométrique décidée après le résultat synthétique, pas une sélection sur BTC. Contrôles de préfixe et de symétrie sur le bras initial, énumération exhaustive des groupes et deux reproductions ; aucune donnée de marché. Rejouer : `node research/trame_parallel/gram_shear_voices.js` puis `node research/trame_parallel/gram_shear_group.js`.
