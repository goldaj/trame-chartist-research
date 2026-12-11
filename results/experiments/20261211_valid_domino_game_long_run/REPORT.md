# VALID · Sans bande de quatre, le jeu et la parité sont identiques

Si toutes les bandes font au plus trois cases, leur valeur vaut 0 (longueur 0 ou 1) ou 1 (longueur 2 ou 3). Le XOR est exactement la parité de la somme des capacités. Une bande d’au moins quatre cases est donc **nécessaire** à la contradiction, quelle que soit la longueur du mot.

Sur les 1 024 mots de dix lettres, les 88 verdicts stricts vérifiés ont tous une telle bande. Si on impose seulement la bande de quatre et la capacité paire après le même garde, on obtient 103 clôtures et 16 frontières différentes au total : le témoin est proche, mais pas identique. Pour les 88 cas, la capacité vaut 2 dans 74 cas et 4 dans 14, et on observe seulement sept multiensembles de longueurs. Ce résultat explique la faible complexité effective du code ; il ne valide pas un nouveau modèle. Rejeu `node research/trame_parallel/valid_domino_game_long_run.js`, pas d’ajustement.
