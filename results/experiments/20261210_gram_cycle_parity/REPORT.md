# GRAM — la parité des arêtes donne une vraie autre frontière

Le plus petit résidu cyclique non vide apparaît en trois transitions : 0→1→2→0. Un aller-retour annule son arête et ne ferme pas. Ex. **012010** ferme à 3 et **010120** à 5 transitions, bien que les deux mots aient exactement la même longueur, les mêmes extrémités et les mêmes comptes de transitions dirigées, sans boucle sur soi. Dans le deuxième, le retour simple aurait fermé à 2. C'est l'ordre des annulations qui change la coupe, pas les statistiques finales.

Preuve : chaque transition non triviale bascule la parité de ses deux extrémités. Toutes les visites intérieures se compensent deux à deux ; les sommets impairs du résidu sont donc exactement les deux extrémités si elles diffèrent. On peut tester le retour et la présence d'au moins une arête en temps constant par symbole (4 états, 6 arêtes), sans regarder la suite.

**349 520 mots artificiels** testés deux fois, longueurs 2–9, sans accès au marché. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/0b1821b248b0d6b9259d6e284a1e271762a5ef3b). Candidat pour H+1 : comparer au témoin avec mêmes transitions mais comptées sans annulation, au retour simple et à la durée seule. Le résultat ne prédit rien encore et n'ajoute pas une grammaire au compteur marché.
