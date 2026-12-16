# J+1 · Lire les quatre dernières erreurs dans l’ordre n’améliore pas TWIN

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,65 % | 55,70 % |
| Nombre d’erreurs, sans ordre | 53,95 % | 54,73 % |
| Mot chronologique, réappris | 55,45 % | 54,04 % |
| Mot chronologique, figé | 56,24 % | 53,18 % |
| Mot inversé uniquement à l’inférence | 53,14 % | 55,15 % |

L’ordre réel et son inverse produisent **283 / 272 mots différents**, puis **41 / 20 décisions différentes**. Le vrai ordre fait mieux que son inverse en 2020, moins bien en 2021. Contre TWIN, il réussit 7 réparations pour 11 torts, puis 4 pour 10 ; pas de gain directionnel. La Brier du compteur sans ordre est inférieure à celle du mot dans les deux années (**0,242329 / 0,249025** contre **0,242486 / 0,249869**). Le modèle figé bénéficie en partie de la chronologie en 2020, mais perd en 2021.

Le modèle lit seulement les réponses de TWIN déjà closes et ne les utilise jamais pour recalculer une émission passée. Ce test ne certifie pas que les résidus historiques du repère de base ont tous été émis prospectivement dans TRAIN ; il ne valide pas une procédure de production. Précontrôle UTC et mutation des labels/contexte à partir de la coupure réussis. Aucune réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
