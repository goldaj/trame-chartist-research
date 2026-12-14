# Aire par blocs : compression exacte pour le total, pas pour le déclenchement

Si les résumés des blocs sont (x,y,A) et (u,v,B), leur concaténation est (x+u,y+v,A+B+xv−yu). L’associativité découle de la bilinéarité du produit croisé. Sur 15 625 chemins synthétiques, aucune divergence entre la composition et l’aire fine à chaque frontière.

Pour le seuil ±2, **9 544** chemins émettent au pas fin et **8 328** aux seules frontières, même en disposant de l’aire exacte à ces frontières : **1 216** omissions ; parmi celles conservées, **176** premiers signes et **4 104** premiers instants diffèrent. On trouve même deux chemins aux trois résumés de bloc identiques ayant des premiers signes opposés. Exemple : après somme cumulée (−2,0), un aller-retour du second axe à l’intérieur du bloc peut atteindre +2 puis l’effacer avant la frontière ; garder seulement la somme et l’aire interne ne le certifie pas.

Utiliser le petit résumé pour accélérer une **aire cumulée**. Pour un token de premier passage, conserver des détails intra-bloc ou des bornes d’excursions adaptées au point de départ. Aucun score marché.

[Protocole](PROTOCOL.md) · [Code](gram_area_block_composition.py) · [Mesures](metrics.json).