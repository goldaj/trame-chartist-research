# GRAM — l'arbre rationnel est une grille non uniforme

À profondeur quatre, **15 seuils** donnent **31 états**, en comptant séparément l’égalité exacte à un seuil et les intervalles. La frontière de H1-1044/D1-944 est donc réécrivable à l’identique avec une grille fixe de fractions triées. L'ordre des comparaisons de l’arbre n’ajoute pas d’information : un chemin fixe donne un intervalle ou un point unique, et chaque intervalle ou point fixe le chemin.

Deux tests identiques sur 16 110 fractions pour chacune des six profondeurs. Pour un contrôle de marché honnête, comparer à **15 seuils de capacité identique**, pas à quatre quartiles, et compter les origines où les deux coupures existent vraiment. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/2277844acf0aef2a7c83523a3f1418a5938ee9a3). Aucun nouveau fit ni prévision.
