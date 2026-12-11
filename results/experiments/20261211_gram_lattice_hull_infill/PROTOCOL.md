# GRAM · aire de grille qui s’étend à bord fixe

Geler 11 décembre 07:03 UTC. Les lettres sont des coordonnées sur une grille 4×4. Pour chaque préfixe, l’enveloppe convexe des points observés donne l’aire doublée A, le nombre B de points de grille sur le bord, et I à l’intérieur. Fermer lors de la première croissance stricte d’aire depuis une enveloppe déjà non dégénérée, qui conserve B. Les nouveaux points intérieurs proviennent de l’ordre d’apparition des lettres, pas d’un changement de quadrillage. Le bord désigne un **nombre de points**, pas une longueur euclidienne.

Vérifier sur les 16^5 mots à cinq lettres : enveloppe entière, calcul de B par PGCD et comptage direct de B/I dans la grille, témoin même histogramme et ordre inversé. Les contrôles marché seront l’aire seule, l’ordre inversé, la durée et les marges. Aucun fit ni score BTC.
