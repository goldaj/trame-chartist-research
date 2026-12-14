# VALID · Les interactions explicites ne rattrapent pas la trajectoire à J+1

Protocole préalable 27667917db321d5d982f8b0a394587834b58d879. 726 TRAIN, 1 095 MONITOR 2019–21 appariés ; mêmes champs avant origine, aucune cible future comme entrée. 54 produits entre blocs ajoutés à la tête binaire et standardisés TRAIN. 68 coefficients avec intercept, contre 70 degrés identifiables pour le softmax à six classes. Ce n'est pas une égalité de complexité effective.

| Modèle | BA | Brier |
|---|---:|---:|
| TWIN | 55,062 % | 0,247472 |
| Binaire linéaire | 50,869 % | 0,249626 |
| Trajectoire marginalisée | 52,436 % | 0,249367 |
| Binaire à produits C=.1 | 50,519 % | 0,263937 |
| Même ajout C=.01 (sensibilité) | 51,401 % | 0,253152 |

Le bras quadratique principal change 326 décisions contre la trajectoire. Delta [−4,235 ; +0,404] pp vs trajectoire et [−8,024 ; −1,038] pp vs TWIN (percentiles mensuels 5–95). Sur 65 cas d'unanimité du menu natif, il a 8 bascules absentes des deux bras anciens, dont **3 réparations et 5 nuisances**. Les trois réparations ajoutent +0,295 point au plafond théorique, médiane exacte du contrôle aléatoire stratifié. Ni gain ni diversification robuste ; les interactions ajoutées en bloc ne suffisent pas. Aucun score unitaire ni réserve.
