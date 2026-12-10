# GRAM · RANKVOTE, fermer sur un cycle majoritaire
À chaque nouvelle observation, trois champs comparent des paires d’observations passées ; deux votes stricts dans le même sens créent une flèche. Le mot se ferme sur le premier triangle A→B→C→A. Les égalités s’abstiennent. Le test ne dicte aucun redécoupage du passé.

Deux entrées à quatre observations ont exactement les mêmes trois nombres d’inversions (2, 2, 2), mais la première ferme et l'autre non. Sur 15 012 cas de rangs sans égalité, l'oracle indépendant par tri topologique et la détection du triangle donnent le même verdict ; 4 670/14 400 configurations à cinq observations ferment (la première colonne est fixée à l’identité, donc la distribution des durées n’est pas une estimation chronologique). Avec égalités, le mot continue d’exiger un triangle : le tri topologique n’est plus un oracle équivalent pour des graphes incomplets.

Pour un éventuel essai : corps, mèches et volume en rangs, mêmes coupures sans identité des trois comparatifs, coupure fixe et permutation des votes sur support commun. Aucun marché ni score prédictif n’a été testé. Rejouer avec `python research/trame_parallel/gram_rankvote.py`.
