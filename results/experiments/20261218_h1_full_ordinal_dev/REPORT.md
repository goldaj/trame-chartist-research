# BTC H+1 — le rang complet n’améliore pas le test 2019

[Protocole](PROTOCOL.md) fixé au commit `0eee23bda1af993ad1e6db704ac57d1de1f86f8b`. Ajustement sur 17 517 heures 2017–18, évaluation de développement sur 8 760 heures 2019. Les 8 760 labels concordent avec les clôtures indépendamment relues. Aucune mesure sur 2020–21 dans cette expérience ; réserve 2022–26 fermée.

| Bras | Balanced accuracy | Réparations / dégradations vs CUT | Borne inf. 95 %, pp vs CUT |
|---|---:|---:|---:|
| CUT | 57,282 % | — | — |
| Sac canonique | 57,241 % | 342 / 331 | −0,444 |
| Signes adjacents | 56,874 % | 426 / 447 | −1,048 |
| Rangs complets | 56,801 % | 427 / 455 | −1,089 |
| Rangs après permutation | 56,915 % | 354 / 372 | −0,890 |

Les rangs distinguent bien les 120 permutations de cinq valeurs distinctes en fixture. Cette capacité supplémentaire ne rend pas les prédictions meilleures sur 2019 avec ce correcteur : **−0,481 point** par rapport à CUT, derrière les signes et le témoin permuté. Pas de promotion ni de nouvelle ouverture de période pour rattraper le score. Ce n'est pas une évaluation indépendante de CUT lui-même : la référence CUT existante est une trace de développement, réutilisée sur les mêmes origines pour les comparaisons.

Exécuter `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py ROOT BANK` ; deux relectures donnent des [métriques](metrics.json) byte-identiques. SHA-256 du code : `602eea1a4a24b68c1cc1653101dd52a35529175311e6ecadb54b1213ef0d28f7` ; métriques : `18073c9b842b920cec302704cb24ba0034e45e51e3c9a559a0b78228c63b2081`. Aucun prix ou poids individualisé publié.
