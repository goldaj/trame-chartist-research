# GRAM · Le sens de lecture synchronise un automate

Les quatre lettres agissent sur trois états : rotations opposées et deux fusions voisines. Suivre l'image de tous les états possibles, d'un côté dans le sens du marché, de l'autre dans le sens inverse du même préfixe clos. Les cardinalités sont non croissantes à l’extension : on postcompose dans un sens, précompose dans l’autre. Attendre un préfixe d’au moins deux lettres laissant deux états possibles dans les deux sens, puis fermer quand le sens direct est certain mais que l’inverse garde exactement deux états. Aucun retour en arrière ni remplacement de l’état initial entre étapes du préfixe.

Sur 65 536 mots synthétiques, 17 283 clôtures, 31 068 différences sous inversion. `03200000` coupe au troisième pas, tandis que `32000000` ne coupe pas : même histogramme. Garder la durée, l'âge de l'accord préalable, l’état d’arrivée direct et l’état exclu dans la lecture inverse. Témoins : durée, histogramme, synchronisation directe sans réserve inverse, permutation fixe des lettres et lecture temporelle inversée. Ne pas traiter des noms d'états renommés comme une deuxième grammaire.

Aucune donnée de marché ; rejeu `node research/trame_parallel/gram_automaton_reset_orientation.js`.
