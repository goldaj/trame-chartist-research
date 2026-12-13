# GRAM — un signal de régime trop rare ne suffit pas, même parfait

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Fixture 20/80](../20261213_gram_halfday_coupling_identifiability/REPORT.md)

**441 cas exacts**. Deux régimes aussi fréquents que l'autre, l'un à 20 % de hausses et l'autre à 80 %. Si un indice apparaît dans une fraction (c) des jours de chaque régime et identifie ce régime avec précision (p), la précision équilibrée est **0,50 + 0,30 × c × (2p−1)** avec repli à pile ou face. C'est l'effet combiné, pas simplement la précision du régime annoncé.

| Couverture symétrique | Précision minimale du lecteur pour 60 % |
|---|---:|
| 25 % | Impossible même à 100 % : plafond 57,50 % |
| 1/3 | 100 % |
| 50 % | 83,33 % |
| 100 % | 66,67 % |

Lorsque l'indice parfait ne couvre que le régime haussier, le même score global de 65 % s'obtient avec des rappels **90 % hausse / 40 % non-hausse**. Un journal de test doit donc publier la couverture par régime et les deux rappels, en plus de la performance agrégée. Inverser le lecteur produit le score miroir (somme des scores 100 %). Deux énumérations exactes sur grille de 5 points ; seuils du tableau issus de la formule continue. Cet exemple **ne fixe aucune borne pour CUT/TWIN réels**, où le repli n'est pas aléatoire et les régimes ne sont pas observés. Aucun prix ni réserve.