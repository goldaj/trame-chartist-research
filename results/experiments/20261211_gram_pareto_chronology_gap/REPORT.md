# GRAM · retard de chaîne de dominance à deux coordonnées

Le calcul exact est reproduit sur **6 884 ensembles** décodés et **1 285 préfixes chronologiques** échantillonnés selon le pas fixé. Sur **1 048 576 mots** à cinq lettres, **78 084** (7,45 %) ferment : 24 720 au quatrième pas, 53 364 au cinquième. Inverser le mot change la date ou l’existence du premier arrêt dans 142 724 cas.

Exemple à deux axes : `[6,10,5,0,0]` commence par (2,1)→(2,2), puis arrive (1,1) puis (0,0). Réordonnés, les quatre premiers points donnent une chaîne de longueur 4 ; dans l’ordre réel, elle ne dépasse pas 2, et la coupe a lieu au quatrième pas. `[10,6,5,0,0]` ne ferme pas avec les mêmes points, car l’accord initial utile manque. Le témoin à marges fixes mesure bien l’ordre et non un changement de support.

Contrôles du futur pilote : les deux longueurs séparées, durée, marges et axes pris à des délais différents. Aucun ajustement ni score BTC. Deux rejeux identiques : `node research/trame_parallel/gram_pareto_chronology_gap.js`.
