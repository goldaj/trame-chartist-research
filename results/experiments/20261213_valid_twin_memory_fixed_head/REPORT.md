# D1 : le contenu de la mémoire aide un correcteur faible, pas TWIN

Rejeu des diagonales du [test mémoire](../20261213_d1_twin_classwise_error_memory/REPORT.md), 365 jours 2021. TWIN **55,698 %**, Brier **0,249911**. Tous les bras sont évalués avec coefficients figés et seuil TWIN, aux mêmes dates.

| Canal d'entraînement | Récent en inférence | Retard 32 jours en inférence | Canal neutralisé |
|---|---:|---:|---:|
| Récent | 53,532 % | **53,812 %** | 50,134 % |
| Retard 32 jours | 52,448 % | **53,745 %** | 50,709 % |

Avec la tête entraînée sur le canal récent, la réinjection de sa mémoire gagne **3,398 points** sur la neutralisation (23 réparations, 11 dégâts, IC [0,883 ; 6,084]) mais perd **0,281 point** contre le canal retardé passé par **la même tête** (IC [−2,401 ; +1,564]). Les Brier correspondants 0,251310/0,251238/0,251556 restent au-dessus de TWIN. La tête retardée préfère également le canal retardé, sans établir dans ces intervalles une supériorité générale de la latence. La neutralisation est un diagnostic d'attribution, pas un candidat autonome.

La faible performance n'est pas réductible à l'effet du canal à l'inférence : le profil appris part sous le repère. Les deux comparateurs sont nécessaires avant de déclarer un gain. Pas de nouvelle confirmation, pas de changement de choix, réserve fermée.

Deux rejeux identiques. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <TWIN.npz>`.
