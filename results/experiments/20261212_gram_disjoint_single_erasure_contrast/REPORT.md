# Deux preuves sans point partagé et deux preuves survivantes sont deux propriétés

[Protocole](PROTOCOL.md) · [Code](check.js) · `node check.js`. **D** : un triplet montant et un descendant sans indice commun. **E** : même après retrait de n’importe quel point, il reste au moins un triplet de chaque type. Le triplet choisi peut changer selon le point retiré.

| Corpus exhaustif | Ni D ni E | E seul | D seul | D et E |
|---|---:|---:|---:|---:|
| 40 320 permutations de huit niveaux | 2 860 | **450** | **18 874** | 18 136 |
| 16 384 flux de sept mesures avec égalités permises | 13 340 | 0 | 3 024 | 20 |

`1,0,4,3,2,7,6,5` résiste à chaque effacement sans offrir de paire disjointe. `0,1,2,3,4,7,6,5` fournit deux triplets disjoints mais ne résiste pas à l’effacement d’un des trois points descendants. Aucun des critères n’implique donc l’autre. Les méthodes de calcul E (supprimer un point à la fois ou intersecter les indices de toutes les preuves par direction) concordent sur **56 704** cas. Quand les deux critères sont atteints dans la première grille, D est atteint plus tôt dans 16 344 cas, et E n’est jamais atteint plus tôt dans ce sous-ensemble. Cela ne transforme pas E en simple délai de D, puisque E existe aussi seul.

Les deux propriétés testent des notions différentes de redondance. Pour un futur essai réel : une valeur manquante reste manquante ; comparer les deux frontières sur mêmes heures. Aucun score, aucune donnée de marché ni modification du candidat gelé.