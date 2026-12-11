# GRAM · aire de grille qui s’étend à bord fixe

Le calcul entier d’aire et de bord est confirmé par le comptage des points de grille : **6 884 ensembles** visités, dont 6 694 enveloppes non dégénérées. Sur **1 048 576 mots** à cinq lettres, **225 624** (21,52 %) ferment : 104 832 au quatrième pas et 120 792 au cinquième. Inverser le mot change la date ou l’existence du premier arrêt dans 335 504 cas.

`[9,2,1,0,0]` ferme avec aire doublée 2→4, bord à quatre points inchangé, intérieur 0→1. `[9,2,0,1,0]` ne ferme pas avec les mêmes lettres et la même enveloppe finale. La frontière mesure l’arrivée de nouveaux points intérieurs, non un changement de définition de la grille ou l’aire finale seule.

Deux résultats identiques (`node research/trame_parallel/gram_lattice_hull_infill.js`). À comparer sur BTC à la première croissance d’aire sans condition de bord, à un changement de bord à aire comparable, à la durée et aux marges. Aucun fit ni score BTC.
