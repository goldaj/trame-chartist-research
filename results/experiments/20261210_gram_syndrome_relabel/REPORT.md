# GRAM · Les permutations d’un syndrome ne se valent pas

Sur 16 384 paires de mots, une permutation linéaire inversible commune des labels à trois bits change **zéro** décision. C’est une identité : elle commute avec XOR, conserve zéro et préserve l’égalité. Échanger uniquement les positions 2 et 3 n’est pas un tel renommage : **1 920** décisions changent si on applique l’échange aux deux couches, **1 792** si on ne le fait que pour le volume. Dans ce dernier cas la fréquence totale de fermetures possibles ne change pas (1 792 dans les deux codages) : une fréquence identique ne garantit pas des coupes identiques.

Test exhaustif synthétique, répété à l’identique. Rejouer : `node research/trame_parallel/gram_syndrome_relabel.js`. Aucun prix ou signal prédictif ici.
