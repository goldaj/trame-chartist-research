# VALID — Apprendre à choisir chaque heure : légèrement mieux qu’un retard, pas mieux que le vote

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| CUT | **56,830 %** | 53,807 % |
| Vote causal des quatre | 56,725 % | **54,020 %** |
| Sélecteur, retour à la clôture | 56,379 % | 53,857 % |
| Sélecteur, délai supplémentaire 7 jours | 56,313 % | 53,341 % |

8 760 cas chaque année, menu de prévisions natif identique dans les deux routeurs. Les 1 634 et 2 575 désaccords fournissent assez d’historique à 1 540 puis 2 556 origines. Le sélecteur actif choisit 707 puis 1 583 probas hors CUT ; il ne change que **327 puis 922** signes. En 2020, 146 corrections contre 181 nouvelles erreurs ; en 2021, 464 contre 458. Les deux écarts à CUT sont −0,451 [−0,836 ; −0,059] et +0,050 [−0,586 ; +0,654] point. Brier sans écart établi à CUT les deux années. L’immédiat améliore le point estimé face au retard de +0,066 et +0,516 point, pas face au vote. Il reste très loin du [plafond rétrospectif avec les réponses](../20261216_valid_h1_feedback_oracle_increment/REPORT.md) ; ne pas fusionner les deux mesures ni promouvoir le résultat.

Mêmes jeux de données gelés. Aucun redécoupage d’un expert. Trois grammaires M1/M5/déplacement, routeur conditionné au même signe de CUT et aux précédents désaccords, fenêtre 30 jours et repli natif. Mutation de toutes les futures réponses vérifiée aux deux latences. Rejeu CPU un fil : `python check.py feedback.py parent.py loader.py`, [comparatif parent](../20261216_h1_three_resolutions_feedback/check.py) `641b3d5796e5812bb830574daf8bcdbac276dade`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
