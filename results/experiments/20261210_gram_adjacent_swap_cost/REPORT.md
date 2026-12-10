# GRAM · Quand déplacer coûte plus cher que réécrire

Sur **65 536 paires**, **12 990 fermetures**. L'appariement des occurrences de 1 dans leur ordre minimise les échanges : chaque séparation doit laisser passer au moins la différence cumulée de population en valeur absolue, borne que réalise ce couplage. Le coût exact n'est donc pas le nombre de différences de positions. Par exemple `1000` / `0001` ferme après quatre lettres : trois échanges adjacents ou deux remplacements.

Dans ce périmètre, **aucune première fermeture** n'a un déplacement signé nul. On ne peut pas prétendre avoir trouvé un témoin qui satisfait également cette condition à la première coupure. Le filtre reste distinct du retour à moment signé nul : dans le témoin ci-dessus, le déplacement signé est non nul. Il pourra être conservé comme contrôle, pas comme étiquette supposée indépendante. [Code et agrégats](../../../research/trame_parallel/gram_adjacent_swap_cost.js) ; deux passes concordantes, aucun marché.
