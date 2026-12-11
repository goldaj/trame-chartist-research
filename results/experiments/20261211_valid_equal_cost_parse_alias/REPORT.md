# VALID · Dictionnaire local : le coût se lit dans la durée

Sur 32 768 couples dictionnaire/segment, les 13 458 clôtures à coût égal ont toutes exactement deux analyses du coût retenu. Ce coût se déduit de la durée : 5→2, 7→3, 8→3, 9→4 fragments. L’âge de la première analyse unique ne se déduit pas de la durée seule : pour une durée de 8, elle peut arriver au pas 4 ou au pas 5.

L’égalité de coût ajoute tout de même une contrainte réelle de découpage. En l’ôtant, 14 226 couples ferment, et 2 824 ferment plus tôt ou sans que la version stricte ferme. Exemple : `001100|100100000` admet au pas 6 les longueurs `2+2+2` et `3+3` ; elle ferme dans le témoin mais pas avec la contrainte. Il ne faut donc pas supprimer la règle, seulement les deux champs qui sont des alias exacts dans les fenêtres fixées. Pas de nouveau fit ni score. Rejeu `node research/trame_parallel/valid_equal_cost_parse_alias.js`.
