# J+1 — ce qu'un sélecteur devrait réellement réussir

Sur les sorties historiques de [l'union prix/flux](../20261214_d1_flow_price_repair_union/REPORT.md), la bonne correction est présente dans le menu pour un poids total de **8,442 points** de précision équilibrée. Passer de **54,521 à 60 %** exige **+5,479 points nets**. Même avec zéro erreur nouvelle, il faut ainsi retrouver **64,91 %** de cette masse réparable (66,17 % si on enlève l'apport exclusif du flux).

| Masse réparable que la règle sait capter | Fausses corrections tolérées en points de score | Précision pondérée requise parmi les inversions à cette limite |
|---|---:|---:|
| 50 % | impossible, même sans erreur | — |
| 65 % | 0,008 | 99,86 % |
| 75 % | 0,852 | 88,14 % |
| 80 % | 1,274 | 84,13 % |
| 90 % | 2,118 | 78,20 % |
| 100 % | 2,962 | 74,02 % |

Les poids ne sont pas un pourcentage de dates : ils équilibrent la contribution des hausses et des baisses. Les conditions sont nécessaires sous ce menu historique, **pas** des performances constatées ni des seuils à réajuster après coup. Pour comparer une nouvelle famille, mesurer **ensemble** la part d'erreurs anciennes qu'elle sait effectivement corriger et celles qu'elle introduit sur des dates nouvelles, avec repli hors support.

Reproduction : `node budget.mjs ../20261214_d1_flow_price_repair_union/metrics.json`. Calcul effectué sur agrégats, aucune nouvelle cible ou réserve lue.
