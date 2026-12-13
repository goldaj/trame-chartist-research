# VALID · Le nombre de saturations ne suffit pas, leur excès signé oui

Pour chaque arbre de réductions, la sortie vaut **somme brute − somme des excès signés**. Les deux sorties ont des signes strictement opposés si et seulement si la somme brute se trouve strictement entre leurs excès cumulés. Vérification sur **93 750 préfixes** ; les **180** premières clôtures de GRAM (120 à cinq lettres, 60 à six) sont retrouvées exactement.

Les seuls nombres de saturations par parcours et signe, ajoutés à la durée, à l’histogramme et aux bords, laissent **38 classes** ambiguës pour le verdict courant et **82** pour la première clôture (sur 6 713 groupes). Exemple : `+2,+2,+1,−2,−1` et `+2,+1,+2,−2,−1` ont tous deux somme 2, deux excès positifs dans la lecture séquentielle et un dans l’arbre. L’excès dyadique vaut respectivement 2 et 1, ce qui donne 0 dans le premier cas et +1 face à −1 dans le second. Le comptage ne suffit pas.

Le témoin pertinent pour isoler la représentation n’est donc pas « nombre de saturations », mais l’historique des excès signés. Sous ce témoin exact, multiplier les décodeurs d'un même calcul n’ajoute rien. Aucun marché, fit ni prévision. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
