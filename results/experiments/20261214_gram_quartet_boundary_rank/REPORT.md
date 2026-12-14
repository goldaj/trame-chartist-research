# GRAM — six contrastes d'ordre quatre, un seul axe intérieur

Posons B(s) = indicateur « triplet initial s » − indicateur « triplet final s », et D(w) = nombre de w moins nombre de w renversé. Avec x=D(0010), la conservation des passages sur le graphe des triplets donne :

- D(0001)=B(000), D(0111)=−B(111) ;
- D(0101)=x+B(010), D(1011)=x+B(010)+B(101) ;
- D(0011)=B(001)+B(100)+B(000)−x.

Exemple de dérivation : au nœud 010, sorties 0100/0101, entrées 0010/1010 ; le solde vaut −D(0010)+D(0101)=B(010). Les autres lignes suivent de 000, 111, 101 et de la somme des bilans de 001 et 100. Ainsi, à bord égal, le vecteur ordonné des six contrastes vaut **(0,x,−x,x,0,x)**. Cela concerne les contrastes d'inversion, pas l'intégralité des comptages de quadruples.

Aucune divergence dans **36 864** préfixes. Parmi **4 608** à extrémités égales, 480 ont x non nul ; chacun des 64 couples de bords admet plusieurs x au bout de 12 bits. Il existe donc bien un axe intérieur, mais ajouter les six champs plus les bords n'ajoute pas six informations. Les [tests du prototype](../20261214_d1_binary_arrow_routing/REPORT.md) ne valident pas son apport directionnel. Pas de nouvelle variante à tirer de cette seule réécriture.

Reproduction : `python gram_quartet_boundary_rank.py`. Pas d'accès au marché ni score produit ici.
