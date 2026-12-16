# GRAM — Une même concentration peut masquer deux formes très différentes
Fixture exhaustive sur **186** compositions distinctes de somme 24 et **919** de somme 32 (un vote par multiset, pas par ordre). La concentration seule mélange des étiquettes différentes pour **73/186** et **437/919** formes. Ajouter la taille du pic par classes réduit le nombre de formes ambiguës à **35** et **241**, sans les éliminer.

Exemple : `[11,2,2,2,2,2,2,1]` et `[10,5,4,1,1,1,1,1]` ont la même somme (24), la même somme des carrés (146), et leur pic tombe dans la même classe. Les trois plus grands mouvements représentent pourtant **62,5 %** dans le premier et **79,2 %** dans le second.

Ajouter une signature des ex æquo à la concentration réduit davantage ces ambiguïtés (2/186 et 28/919), mais crée **184 et 860 codes distincts** : presque un code par forme, donc peu de réutilisation attendue dans une table de transitions. L'invariance au changement d'unité a été vérifiée sur chaque composition. Les maxima de décodage de ces étiquettes artificielles ne sont pas des taux de prévision. Pour le marché, tester une signature compacte à support comparable, pas un dictionnaire artificiellement plus détaillé.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Résultats et exemples](results.json).
