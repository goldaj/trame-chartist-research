# J+1 — la stabilité comme label auxiliaire n’améliore pas la direction

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Essai antérieur de filtrage](../20261213_d1_train_close_stability/REPORT.md)

**1 826 jours**, même direction et mêmes seuils. Aucune date TRAIN supprimée. Le modèle apprend quatre classes (signe × stabilité des 16 paires de clôtures) et additionne les deux probabilités de hausse. Le témoin à quatre classes conserve la fréquence de stabilité par vraie direction et année TRAIN, mais attribue celle-ci à d'autres observations. Aucune stabilité MONITOR n'est fournie au modèle.

| Tête | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Logistic binaire | 53,911 % | 0,247937 | 170 / 177 |
| Stabilité en label auxiliaire | 53,649 % | 0,247672 | 191 / 202 |
| Même capacité, stabilité décalée | 54,055 % | 0,247926 | 176 / 180 |

L'auxiliaire a un Brier nominalement un peu meilleur que TWIN, mais sa direction est **−0,872 point** sous TWIN et **−0,407 point** sous le placebo (IC mensuel apparié [−1,829 ; +0,947]). Ce test écarte l'idée que conserver, au lieu de supprimer, les exemples instables suffirait à améliorer la prévision avec cette tête. Il ne réfute pas d'autres labels auxiliaires ni d'autres modèles. État de référence exact, deux replays, pas de nouveau seuil, réserve fermée.