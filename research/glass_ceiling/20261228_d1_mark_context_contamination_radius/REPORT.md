# Rayon exact de contamination des tables J+1 (TRAIN seul)

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/62f014d758ba72eba9fa5947a2e0f2692f3abe1d/research/glass_ceiling/20261228_d1_mark_context_contamination_radius/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

**9 680 états de comptes** contrôlés par énumération indépendante, plus 2 500 fixtures OHLC. Toutes les valeurs exactes concordent. La perturbation autorisée déplace un code entre cellules sans toucher à la classe, ni au nombre d'observations de chaque classe. Ce diagnostic ne prétend pas simuler de vraies erreurs de données.

## Pourquoi le rayon est exact

Avec K symboles et masse prior 4, la comparaison des fréquences conditionnelles des deux classes se ramène au signe entier de D du protocole. Pour inverser sa décision, déplacer des observations dans le sens défavorable à D est suffisant : les deux types de déplacement sont indépendants, ont des gains constants et des capacités bornées. Choisir d'abord le type de gain unitaire maximal minimise le nombre d'opérations, par échange. L'égalité est classée 0 ; pour inverser une décision 0, il faut atteindre strictement D>0. Chaque déplacement est individuellement possible pour K≥2. L'énumération compare à toutes les paires de comptes possibles et leur distance L1.

## TRAIN précédant 2020–21 (2 918 observations)

| Bras | Cellules occupées | Rayon min. | Masse en cellules rayon ≤5 | Cellules divergentes de LAST | Masse divergente de rayon ≤5 |
|---|---:|---:|---:|---:|---:|
| LAST | 2 | 23 | 0 / 2918 | 0 | 0 / 0 |
| START | 4 | 11 | 0 / 2918 | 1 | 0 / 346 |
| ARRIVE | 4 | 6 | 0 / 2918 | 1 | 0 / 297 |
| JOINT | 14 | 4 | 83 / 2918 | 5 | 52 / 514 |
| COUNT | 8 | 3 | 212 / 2918 | 3 | 212 / 712 |
| LAG-JOINT | 14 | 1 | 649 / 2918 | 4 | 149 / 1237 |
| LAG-COUNT | 8 | 1 | 304 / 2918 | 2 | 0 / 1088 |
| RICH | 16 | 1 | 1624 / 2918 | 10 | 1616 / 1726 |
| RICH-COUNT | 47 | 1 | 498 / 2918 | 20 | 93 / 779 |
| RICH-LAG-COUNT | 50 | 1 | 899 / 2918 | 22 | 413 / 1406 |
| BODY | 4 | 2 | 26 / 2918 | 1 | 12 / 12 |

- LAST a un rayon minimal de 23 ici, et aucun compte à rayon ≤10. En revanche le RICH divergente de LAST est fragile : 1 616/1 726 observations ont un rayon ≤5, soit 93,63 %. Il s'agit de masse TRAIN, pas de probabilité de dégradation hors échantillon.
- RICH-COUNT réduit cette concentration à 93/779 (11,94 %) et avait amélioré RICH sur 2020–21, mais pas LAST. JOINT a 52/514 (10,12 %) dans les cellules divergentes de rayon ≤5 ; son échec ne s'explique donc pas par cette seule fragilité.
- En TRAIN avant 2018, LAST lui-même a un rayon minimal 3 (toutes 2 188 observations en cellules à rayon ≤5). Une marge stable à une date ne garantit pas une orientation stable. Dans le TRAIN avant 2017, COUNT diverge sur 455 observations, dont 134 à rayon ≤2 ; les autres divergences ne sont pas nécessairement informatives.

## Décision de recherche

La sensibilité exacte aux déplacements de contexte est une dimension objective de contrôle du surapprentissage, complémentaire du bootstrap et de l'occupation. Elle **n'explique pas tout le plafond** : les bras dont les cellules sont relativement robustes peuvent également échouer. Ne pas traiter les rayons comme des poids optimisés a posteriori et ne pas sélectionner une règle à partir de ces résultats. Aucun score DEV recalculé, aucune nouvelle simulation marché, aucune réserve ouverte.
