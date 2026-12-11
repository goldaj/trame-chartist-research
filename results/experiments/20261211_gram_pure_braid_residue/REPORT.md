# GRAM · tresse non effacée à permutation neutre

Les deux modifications de brins vérifient les relations d’inverse et ABA=BAB ; le déterminant vaut 1 sur **523 776 préfixes interrogés**. Sur les **65 536 mots** à huit pas, **696** (1,06 %) ferment : 256 au pas 6, 440 au pas 8. Inverser le mot entier change la première clôture de 496 mots ; l’inversion n’est pas assimilée à inverser chaque croisement.

`31120000` coupe au pas 6, le premier retour utile dans ce mot laisse la matrice `[[3,4],[2,3]]`. `32110000` ne coupe pas malgré les mêmes lettres. Les deux comptes nuls ne sont que des gardes sur les lettres choisies, et la matrice identité n’est pas présentée comme un certificat universel d’annulation. Le pilote devra comparer premier retour sans matrice, même masque et durée, et distinguer un booléen de reste d’une amplitude de matrice.

Deux résultats identiques (`node research/trame_parallel/gram_pure_braid_residue.js`). Aucun fit ni score BTC.
