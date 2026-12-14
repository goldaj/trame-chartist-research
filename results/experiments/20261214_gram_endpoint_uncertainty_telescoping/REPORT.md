# GRAM : le même point intermédiaire ne multiplie pas l’incertitude

77 760 fenêtres comparées aux réalisations extrêmes ; 38 880 préfixes conformes. Le témoin à variations indépendantes élargit 30 132 fenêtres et renonce à 5 022 certificats à seuil égal. Exemple (centre, rayon) : `[[2,1],[-2,1],[-2,0],[-2,0],[-2,0]]` ; le parseur exact ferme, le témoin pas. Aucune taxe de bruit ajoutée pour une valeur qui entre une fois positivement et une fois négativement.

La méthode ne supprime pas l'incertitude d'une donnée provenant d'une autre venue ou d'un autre instant. Il faut d'abord certifier que c'est la même observation. Les résultats sont synthétiques, pas un signal ni un score de prévision. [Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`).
