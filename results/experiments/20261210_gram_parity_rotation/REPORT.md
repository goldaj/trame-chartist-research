# GRAM · La parité terminale est invariante par rotation, pas la frontière

Parmi **4 096** mots de longueur sept dont les deux marges finales sont paires, les cinq bits finaux de DUAL-PARITY sont identiques pour chaque rotation. Pourtant **1 743** (42,6 %) changent d’instant de fermeture ; dans 735 cas certaines rotations restent ouvertes et d’autres ferment. Seuls les préfixes de longueur au moins quatre sont candidats.

Preuve : déplacer un premier événement (x,y) en fin de mot retire du compteur A→B x(B−y) et y ajoute y(A−x), avec A,B les totaux du mot. Leur différence modulo 2 vaut xB+yA, nulle pour marges paires ; B→A se traite de même. Les marges et co-occurrences ne changent pas en réordonnant. Ainsi une statistique finale peut cacher un choix d’ancre significatif pour le découpage. Comparer à l’avenir la phase ancrée et un témoin circulaire uniquement sur des fragments **déjà clos**. Aucun ajustement ni accès aux cours, deux replays privés.
