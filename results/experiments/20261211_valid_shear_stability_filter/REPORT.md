# VALID · Les cisaillements isolent un filtre spectral presque redondant

Sur 524 288 préfixes des 65 536 mots complets, le déterminant entier est toujours 1 et le seuil préparé en entiers concorde partout avec les valeurs propres explicites du produit normalisé. La règle stricte ferme 4 712 fois ; la même première amplification après le garde, sans exiger une stabilité spectrale à la clôture, ferme 4 740 fois. Le témoin ferme plus tôt ou sans clôture stricte sur **44 mots (0,067 %)** ; le filtre change donc peu, mais pas zéro.

La norme par lignes diffère réellement : 6 944 frontières changent à information identique. À ne pas confondre avec la transposition de **chaque opération sans renverser l’ordre**, qui conjugue ici par échange d’axes et ne change aucune frontière selon la norme par colonnes. Transposer le produit entier exige aussi de renverser l’ordre de composition. Aucun nouvel ajustement ; rejeu `node research/trame_parallel/valid_shear_stability_filter.js`.
