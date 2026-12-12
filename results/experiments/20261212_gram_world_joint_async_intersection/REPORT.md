# GRAM — Un token monde peut conserver une mémoire locale après rupture d’un autre actif

Sur **46 656 chemins** de deux blocs à observations synchrones, les deux découpages coïncident (dates et sens) sur **44 496** chemins, soit 95,37 %. La mémoire locale génère **49 932** frontières contre **48 636** en coupe conjointe (+2,66 %), et signale les deux axes ensemble 9 684 fois contre 8 820. Préfixes inchangés pour tous les chemins. La mémoire asynchrone produit plus de frontières sur 1 296 chemins, jamais moins.

Pourquoi ce dernier résultat est structurel : l’union des découpages locaux constitue une partition compatible avec un vecteur constant dans chaque segment. Le découpage conjoint calcule en ligne le plus long préfixe compatible, donc minimise le nombre total de segments par la [preuve d’échange](../20261212_gram_quote_minimality/REPORT.md), qui vaut aussi pour les rectangles. Il peut raccourcir artificiellement la mémoire d’un axe qui n’a pas déclenché la coupure.

Exemple : les deux axes commencent à [0,0]. Ensuite B passe à [1,1] et A s’élargit à [0,1]. Puis A passe à [1,1], B s’élargit à [0,1]. La coupe conjointe ne garde que la rupture de B ; la mémoire locale garde ensuite celle de A, dont la contrainte [0,0] subsiste. Ces deux éléments peuvent constituer un **seul token par instant**, avec sens et âge distincts par axe. Ne pas prendre les fréquences de la grille pour des probabilités réelles ni les frontières de l’horloge macro pour des mises à jour d’un marché fermé.

Reproduction : `node check.js`, sans dépendance. [Protocole](PROTOCOL.md). Aucun score BTC.
