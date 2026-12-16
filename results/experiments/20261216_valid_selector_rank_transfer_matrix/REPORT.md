# VALID — À J+1, le classement de 2020 se retourne en 2021
Même matrice de variantes préquentielles, aucune modification des prédictions ou des seuils. On vérifie si le rang d’un décodeur sur ses gains de précision équilibrée se transporte entre années. La référence CUT/TWIN est incluse comme bras à effet zéro.

| Horizon | Bras, repère inclus | Paires dont l’ordre s’inverse | Kendall tau-b |
|---|---:|---:|---:|
| H+1 | 7 | 5 sur 20 ordres comparables | +0,488 |
| J+1 | 10 | 31 sur 44 ordres comparables | −0,405 |

Choisir le meilleur bras sur 2020 à **J+1** aurait retenu la mémoire de sept désaccords (+2,172 points sur 2020), qui finit **7e sur 10** en 2021 et recule de **2,007 points** face à TWIN. En 2021, se contenter de TWIN est meilleur ou ex æquo avec tous ces bras. À **H+1**, le même type de règle reste premier, mais son gain de **0,082 point** ne résiste pas aux [intervalles par mois](../20261216_valid_h1_feedback_replica_paired_ci/REPORT.md).

Ce diagnostic n’est pas une restriction au changement annuel : le sélecteur conserve le droit de changer à chaque origine. Il montre qu’un classement calibré en 2020 ne suffit pas à guider ces choix J+1. Familles corrélées, comparaison exploratoire, aucun test de significativité ni lot indépendant. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json) · [Matrice parent](../20261216_valid_recent_feedback_replication_gate/metrics.json). Réserve fermée.
