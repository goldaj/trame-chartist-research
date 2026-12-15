# VALID H1 : apprendre des désaccords récents ne récupère pas le plafond

[Protocole](PROTOCOL.md) · [code](check.py) · [métriques](metrics.json) · [menu d’oracle précédent](../20261215_valid_h1_knn_native_menu/REPORT.md). Rejouer avec le [script amont gelé](../20261215_h1_recurrence_neighbor_decoder/check.py) en argument.

Sur **17 520 heures de 2020–21**, le menu restreint propose 2 199 bascules lorsque CUT et la régression s’accordent mais qu’au moins deux décodeurs d’analogues s’opposent. Il contient **1 061 réparations** potentielles et plafonne à **61,36 %** si le choix utilise chaque réponse, contre **55,31 %** pour CUT. Ce plafond descend à **59,81 %** en 2021.

| Politique | Précision équilibrée | Réparations / dégradations | Diff. vs CUT, IC par mois |
|---|---:|---:|---:|
| Suivre toute contestation majoritaire | 54,86 % | 1 061 / 1 138 | −0,45 pt [−1,00 ; +0,13] |
| Apprendre des 64 derniers cas par direction CUT | 55,44 % | 214 / 185 | +0,13 pt [−0,07 ; +0,35] |
| Séparer aussi votes 2/3 et 3/3 | 55,24 % | 159 / 166 | −0,07 pt [−0,31 ; +0,18] |

Le modèle à deux historiques ne saisit qu’environ **20 %** des réparations accessibles tout en introduisant 185 erreurs. Son +0,34 pt en 2021 ne se réplique pas en 2020 (−0,07 pt), et le regroupement plus fin ne l’améliore pas. Changer les labels à partir du milieu de l’échantillon ne change aucune décision précédente ni la première décision à cette frontière (test exécuté pour les deux variantes). La fenêtre est exploratoire et ne confirme aucun gain directionnel. Réserve 2022–2026 fermée.
