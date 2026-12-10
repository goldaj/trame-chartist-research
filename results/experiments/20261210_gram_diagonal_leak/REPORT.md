# GRAM · La poche qui fuit en diagonale
Dans une grille à trois voies, une poche orthogonale est exactement une suite centrale de zéros bordée à gauche et à droite par un un, et couverte de uns au-dessus et au-dessous. Elle communique en diagonale avec l'extérieur exactement s’il reste un zéro en haut ou en bas de l’une des deux colonnes latérales. Ce fait autorise un encodeur causal à mémoire constante, sans remplissage de grille. Le token peut distinguer la longueur de la poche et le côté de la fuite, par rapport à une vraie fermeture sans fuite.

Deux fixtures aux mêmes histogrammes par voie ferment au quatrième symbole ou pas du tout, et l’ajout d’un suffixe ne réécrit pas la coupe. Sur **32 768** grilles 3×5, **3 078** contiennent une poche à fuite, **208** contiennent une poche étanche aux deux règles, sans supposer les deux classes disjointes au niveau de la grille. Aucun désaccord avec l’exploration explicite des deux connectivités ; deux rejeux identiques.

**Pilote proposé :** corps, volume et déséquilibre de mèches binarisés avant la fenêtre, trois ordres de voies définis à l’avance ou deux témoins fixes, durée et masque appariés, permutation conservant les comptes. Comparer poche orthogonale seule, poche étanche et fuite exacte en gardant la première clôture. Aucun ajustement, aucune revendication prédictive, pas de nouveau numéro avant l’essai sur les données autorisées.

`node research/trame_parallel/gram_diagonal_leak.js`
