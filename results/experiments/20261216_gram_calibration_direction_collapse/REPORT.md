# GRAM · Une meilleure Brier peut masquer une prévision à classe unique

Fixture à quatre cellules équiprobables, avec seuil directionnel historique maintenu à 0,62 dans tous les bras. Les risques ci-dessous sont exacts pour le simulateur, sans estimation sur un échantillon de marché.

| Bras sur la population stationnaire fictive | Brier ↓ | Part de hausses prédites | Précision directionnelle équilibrée |
|---|---:|---:|---:|
| Repère | 0,2845 | 50 % | 58,33 % |
| Intercept de recalibrage seul | 0,2361 | 0 % | 50,00 % |
| Intercept + signal nouvellement appris | **0,2312** | 0 % | 50,00 % |
| Signal recentré, sans intercept | 0,2796 | 50 % | 57,29 % |
| Recalibrage avec côté de décision préservé | 0,2422 | 50 % | 58,33 % |

La Brier baisse de **18,7 %** avec la correction complète, alors que toute prévision devient « baisse ». L’intercept à lui seul produit cet effondrement ; le signal appris n’en est pas la cause. Empêcher le franchissement préserve les décisions mais ne peut pas les améliorer par construction.

Retirer l’intercept rend à nouveau les deux décisions possibles, sans garantir qu’elles soient mieux classées. Quand le niveau revient à celui du repère, le signal centré donne **57,43 %** contre **58,49 %** au repère ; si la relation du signal s’inverse, il chute à **42,57 %** alors que le taux de hausses prédites reste 50 %. L’équilibre des décisions n’est donc pas non plus une preuve de qualité. Même l’oracle probabiliste simulé reste à 50 % sous le seuil historique dans le régime stationnaire : optimisation de la Brier et discrimination à seuil fixe sont deux objectifs distincts.

Pour les pilotes TRAME, afficher systématiquement répartition des décisions, Brier et direction côte à côte, et distinguer un changement d’intercept d’un apport du token. L’ablation sans intercept est un diagnostic, pas un réglage à sélectionner sur le lot test. Aucun cours ou score BTC.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Chiffres](results.json).
