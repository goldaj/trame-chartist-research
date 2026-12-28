# Marge exacte de suppression de l'orientation LAST J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/3effdbad7c3d46fcdd637d98826c5f66b3ef873c/research/glass_ceiling/20261228_d1_last_orientation_deletion_margin/PROTOCOL.md). 1 044 tables synthétiques avec classes présentes et déterminant non nul : l'énumération limitée aux deux cellules favorisant l'orientation concorde avec énumération des quatre cellules. Sur TRAIN historique uniquement, six menus, lissés et non lissés. Ni nouveau modèle ni lecture de cibles après 2019.

| Fin TRAIN | N | Orientation s=2 | Suppressions arbitraires min | Bloc contigu min | Préfixe min |
|---|---:|---|---:|---:|---:|
| 2014 | 1085 | persistance | 29 (2,673 %) | 139 | 686 |
| 2015 | 1450 | inversion | 10 (0,690 %) | 12 | 14 |
| 2016 | 1816 | inversion | 29 (1,597 %) | 76 | 84 |
| 2017 | 2181 | inversion | 2 (0,092 %) | 2 | 4 |
| 2018 | 2546 | inversion | 38 (1,493 %) | 113 | 124 |
| 2019 | 2911 | inversion | 45 (1,546 %) | 134 | 2558 |

**Diagnostic :** sur TRAIN fin2017, **2 observations sur 2 181 (0,092 %) suffisent à renverser toute l'orientation**, même un bloc contigu de longueur2. Le plus court préfixe est4. Fin2015 : 10 suppressions arbitraires, bloc12, préfixe14. Fin2019 : 45 observations arbitraires, bloc134, préfixe2558. Le lissage de masse4 total ne règle pas l'instabilité, sauf changement minime (fin2018 38 au lieu de39 suppressions arbitraires). Pour tous les menus, minimum arbitraire non strict et strict coïncident et les blocs/préfixes trouvés inversent strictement. Ces suppressions sont **adversariales et choisies à partir de TRAIN**, pas un procédé d'entraînement admissible ni un estimateur de probabilité de renversement réel. Aucune date ou cellule précise n'est publiée.

Preuve du rétrécissement de recherche : si le déterminant initial est positif, restaurer les lignes supprimées du produit négatif ne peut qu'abaisser le déterminant final et maintient les classes ; réciproquement pour un déterminant négatif. On peut donc chercher les suppressions dans les deux cellules favorisant l'orientation initiale, sous contrainte de classe présente. Les minima contigus et préfixes sont examinés avec sommes cumulées des cellules. La fragilité observée de LAST sous changement d'amorçage a une explication quantitative ; elle ne prouve ni signal causale nouveau ni impossibilité des autres grammaires. Pour les comparaisons, toujours support TRAIN commun, et éviter d'interpréter comme découverte le gain contre un LAST inversé.

[Code](run.js) · [Métriques](metrics.json), sans observations individuelles ni table calibrée. Réserve fermée, aucun 60 % confirmé.
