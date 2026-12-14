# J+1 — plus d'historique ancien ne résout pas la dérive des états plats

Même cible vérifiée que TWIN et mêmes **727 jours** 2020–21. Embargo t−1h et précontrôles UTC passés. La plus longue période TRAIN ajoute trois ans : **364 → 1 453 jours** sans réutiliser MONITOR.

| Représentation | TRAIN 2016 | TRAIN 2013–16 |
|---|---:|---:|
| Prix seul | 55,679 % | 52,386 % |
| + fraction plate, tous volumes | 52,183 % | 50,103 % |
| + deux fractions plates, volume nul / positif | 49,712 % | 50,103 % |
| TWIN apparié | **56,487 %** | **56,487 %** |

En TRAIN court, séparer les deux états déplace 336 décisions et coûte **5,967 points** par rapport au prix seul (IC95 mensuel [−10,051 ; −2,172]). En TRAIN long, les deux variantes plates ont le même score global sur ce lot, mais Brier 0,26052 et 0,26516 ; un score identique ne garantit pas des probabilités identiques. Le prix seul long a un meilleur Brier que le court (0,24979 vs 0,25115), mais une direction moins précise.

Distinguer les états reste nécessaire pour ne pas confondre prix plat et volume nul. Les ajouter à cette tête ou augmenter seulement la profondeur d'historique **ne produit pas** un modèle qui transfère mieux. Pas d'ajustement à MONITOR, de frais, de cours individuel ni de réserve.

Reproduction : `python d1_flat_trade_state_transfer.py` depuis la racine des sorties gelées (numéros de millésimes et SHA256 dans le code).
