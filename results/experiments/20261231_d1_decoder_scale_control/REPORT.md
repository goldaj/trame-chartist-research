# J+1 · Même information, unités différentes

Protocole avant calcul `4b2652d69690fe7e76993f56924fe103e3b33780`. 36/36 BA témoins parent,225 couples géométriques,25 codes,116 préfixes; deux relectures 8,852/8,927 s identiques. STD et STD-SMALL donnent probabilités à 1e-10 et décisions strictement égales sur tous les lots.

| DEV | LAST | COUNT | JOINT | PERM-JOINT | LINEAR-LAST | RAW4 | RAW-SMALL | FLOOR | FLOOR-SMALL | STD | STD-SMALL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 45.337 | 45.337 | 44.059 | 47.663 | 44.059 | 47.663 | 44.059 | 47.663 | 47.663 |
| 2016 | 46.932 | 54.954 | 52.894 | 52.894 | 46.932 | 45.852 | 46.932 | 45.852 | 46.932 | 47.353 | 47.353 |
| 2017 | 53.403 | 49.180 | 46.707 | 46.707 | 53.403 | 46.200 | 53.403 | 45.524 | 53.403 | 45.524 | 45.524 |
| 2018 | 55.632 | 51.347 | 48.411 | 48.411 | 55.632 | 46.118 | 55.632 | 46.118 | 55.632 | 46.118 | 46.118 |
| 2019 | 48.995 | 50.239 | 47.298 | 47.298 | 48.995 | 48.945 | 48.995 | 48.945 | 48.995 | 48.879 | 48.879 |
| 2020 | 57.362 | 52.992 | 49.907 | 49.907 | 57.362 | 54.408 | 57.362 | 54.408 | 57.362 | 54.408 | 54.408 |

**Le changement d'unité crée un faux gain sans aucune information supplémentaire.** Les quatre colonnes multipliées par .01 deviennent si peu influentes avec la pénalité fixe que les douze RAW-SMALL/FLOOR-SMALL de six fenêtres sont exactement LAST. Récent RAW4 54,408→57,362 SMALL (119R99D, 218 bascules, borne −0,240pp vs RAW4); le Brier équilibré .249526→.249298, mais 0 décision supplémentaire correcte face à LAST. En 2018, RAW4 46,118→55,632 SMALL, borne +5,022pp vs RAW4, uniquement retour à LAST. La standardisation sans plancher restitue la même décision quelle que soit l'unité, mais ne résout pas la faiblesse du signal : récent54,408%, Brier .249645, et en 2017 STD45,524% contre LAST53,403%. En 2016, STD47,353 BAT RAW45,852 (borne+.054pp) mais reste sous COUNT54,954.

Sur 30 autres scores, 0 bornes positives LAST, 4 COUNT, 0 conjointes, 12 alias LAST, 6 positives contre RAW4, aucun ≥60%. Aucun gain robuste ni nouvelle stratégie promue. L'invariance à l'unité est un contrôle nécessaire pour attribuer un gain au langage ; supprimer un plancher peut préserver mauvais signal autant que bon. Aucune réserve consultée.
