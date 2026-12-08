# H1-475 NESTFORK — arbre de correction sur la pile d'inclusions
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/nestfork_h1.py) · [Agrégats](metrics.json)

Sur 43 800 origines, dont 43 056 ajustables, l'arbre d'inclusions choisit le nombre de dépilements comme première division dans 31/59 mois évalués (52,54 %). Ce choix répété à l'entraînement ne s'accompagne pas de gain aux mois suivants. Les cinq premières divisions possibles observées correspondent aux indices de colonnes publiés dans l'agrégat.

| Bras | Exactitude équilibrée | Brier | Décisions changées vs CUT |
|---|---:|---:|---:|
| Arbre d'inclusions | 55,473 % | 0,245739 | 1 707 |
| Arbre de largeurs | 55,528 % | 0,245661 | 1 566 |
| Arbre sans grammaire | 55,523 % | 0,245700 | 1 620 |
| Ridge d'inclusions | 55,513 % | 0,245651 | 883 |
| CUT | 55,714 % | 0,245642 | 0 |

Écart vs CUT −0,241 point, IC 95 % par mois [−0,429 ; −0,045] point. L'écart vs Ridge traverse zéro. Pas de changement de référence. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16/scikit-learn 1.8.0, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/nestfork_h1.py exotic475/a`. Fixtures et hachage de la source vérifiés. Deux répétitions identiques octet pour octet ; SHA-256 agrégat `b5c2d180c80f298e8bd854ac2faaa8584602d900b84fb40a3eff9fc947f58e44`, archive privée `8ce499a3c8fed0728a7751e7063493fb804e405ca17e400946f5b38d85c5166b`. Aucune prévision individuelle publiée.
