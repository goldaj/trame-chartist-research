# GRAM · Fermer quand les directions entourent vraiment l’origine

**Les extrêmes par axe ne suffisent pas.** Sur 256 supports possibles, 131 entourent strictement l’origine et 30 autres ont pourtant les quatre signes marginaux. Exemple : NE, NW, SE. Les quatre signes apparaissent, mais les trois rayons sont dans un demi-plan fermé et l’origine n’est pas à l’intérieur.

Le plus grand intervalle circulaire sans rayon doit être strictement inférieur à 180° : sinon un demi-plan fermé contient tous les rayons. Réciproquement, si l’origine n’est pas strictement intérieure, un tel demi-plan existe. Un masque de huit bits conserve les directions ; les 256 valeurs peuvent être précalculées. Les silences gardent le masque sans le compléter. À chaque première fermeture, on émet et on vide le masque.

Sur **59 049** mots synthétiques de longueur cinq, **15 000** ont des frontières différentes du témoin marginal ; 9 840 ne ferment que chez le témoin. À histogramme égal, E/N/SO/E ferme à 3, E/N/E/SO ferme à 4. Équivalence confirmée par produits croisés exacts, rotations des lettres et comparaison de tous les préfixes. La rotation porte sur les lettres abstraites, pas sur le procédé qui transforme des cours en signes.

Étape empirique possible : constituer deux axes à dates observables et même granularité ; comparer, en plus du témoin ci-dessus, les *mêmes* heures de fermeture avec et sans information conjointe. Le test présent ne dit rien sur la prédiction du BTC. Reproduction : `node run.js`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).