# VALID · Une coupure fusionnée vient d’extrêmes qui ne s’alignent pas

Pour chaque position de [GRAM](../20261211_gram_isotone_fusion_break/REPORT.md), la projection isotone change strictement de niveau si le minimum des moyennes des préfixes à droite est supérieur au maximum des moyennes des suffixes à gauche. Les deux valeurs sont les niveaux extrêmes des projections faites séparément sur ces deux côtés : quand elles sont strictement ordonnées, les deux projections peuvent être concaténées sans fusion.

Si sur un côté les deux composantes partagent au moins une même longueur extrémale, l’extrême de leur somme est la somme des extrêmes. Une frontière non présente dans les composantes ne peut donc émerger **que si** les longueurs extrémales diffèrent sur au moins un côté (ce n’est pas suffisant). Vérificateur JS indépendant : sur les 738 frontières, 342 séparent les extrêmes uniquement à droite, 358 uniquement à gauche, 38 des deux côtés. Le signe et l’excès ont les mêmes masses d’ensemble avant/après fusion, pas les mêmes fenêtres qui portent le niveau local.

Témoin proposé : écart des longueurs extrémales sans projection riche, puis durée, histogramme et enlèvement de certaines marges. La collision montre une différence de représentation ; aucun BTC ni fit ni compteur modifié. [Script Python](../../../research/trame_parallel/valid_isotone_extremum_witness.py).
