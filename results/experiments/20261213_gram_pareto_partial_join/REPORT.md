# GRAM · Le joint partiel garde une information que les records perdent

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/2b2a206bb1e6daf7638cf12d569b99a5db1549f7) · [Code](check.js). Une arrivée sans nouveau record ferme si elle domine au moins deux anciens maxima tout en laissant au moins un rival. Contrairement au [joint intégral](../20261213_gram_pareto_join_state/REPORT.md), deux fronts ayant les mêmes records, le même bit de présence du point maximum et la même largeur peuvent donner des décisions différentes.

Exemple : les fronts **{(0,2),(1,1),(3,0)}** et **{(0,2),(2,1),(3,0)}** ont tous deux maxima par axe (3,2), largeur 3 et coin (3,2) absent. La même arrivée (1,2) domine deux points du premier front, un seul du second ; la coupe partielle n’a lieu que dans le premier cas. Il existe 16 collisions sur 1 104 requêtes testées sur les 69 fronts non vides de 4×4, aucune sur les 171 requêtes en 3×3. L’absence de collision concerne ce résumé de l’état, pas toutes les autres réductions possibles.

| Grille, mots de longueur 5 | Joint partiel | Joint intégral | Les deux |
|---|---:|---:|---:|
| 3×3, 59 049 | 324 (0,55 %) | 6 016 | 12 |
| 4×4, 1 048 576 | 11 400 (1,09 %) | 75 640 | 240 |

Les deux résultats peuvent coexister, mais le partiel arrive en premier dans tous les cas de coexistence de ces fixtures. Recalcul indépendant sur 43 270 préfixes et deux exécutions identiques. La faible couverture exige un contrôle de durée et de nombre d’opportunités avant tout fit. Aucun score BTC ni ajout au registre des grammaires.
