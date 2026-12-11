# GRAM — Le meilleur chemin n’implique pas l’état le plus probable

Deux relectures identiques de 19 683 mots ternaires. **10 038 clôtures (51,00 %)**, réparties également entre les deux sens. Aucun contre-exemple de stabilité aux futurs constants, ni clôture dans le contrôle sans persistance des états.

`000000022` ne ferme pas et `000000202` ferme, à mêmes extrémités, durée et histogramme. Dans le second mot, le meilleur chemin finit à l’état bas mais le poids total des chemins préfère le haut. L’énumération de tous les chemins du mot retrouve exactement le résultat des deux récurrences, après correction de leur normalisation commune sur la première lettre. Le [correctif](../../../research/trame_parallel/gram_path_mass_split_v2.js) ne change pas les comparaisons entre états ni les clôtures ; il met seulement les poids du contre-calcul à la même échelle.

Un futur test doit comparer cette frontière à la préférence marginale seule, au chemin seul et au contexte de signes. Rien ici ne prouve que les états jouets représentent le marché. Aucun test BTC.
