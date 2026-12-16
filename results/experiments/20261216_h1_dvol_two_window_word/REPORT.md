# H+1 — Deux variations DVOL ne font pas un meilleur token d'amplitude
Sur les mêmes **1 367 heures** d'octobre–novembre 2021, TRAIN 2 086 heures, les deux fenêtres DVOL augmentent la diversité d'états, sans gain de prévision.

| Bras en ligne | Token exact | Brier ordinal |
|---|---:|---:|
| Spot seul | 26,77 % | 0,212105 |
| Spot + DVOL à 24 h | 27,07 % | 0,212080 |
| Spot + DVOL à 48 h | 28,24 % | 0,212233 |
| Spot + quatre états des deux signes | 26,12 % | 0,212967 |
| Spot + retournements regroupés | 26,55 % | 0,212761 |

Les quatre états changent 694 décisions d'amplitude, avec au moins 91 observations TRAIN par état ; les nouveaux tokens ne sont donc pas de simples états vides. En ligne, la qualité des probabilités progresse par rapport à la version à quatre états figée (0,214729), sans battre le comparateur spot. Inverser les deux signes ne change aucune probabilité : c'est un renommage, pas un vrai témoin statistique. La direction CUT ne change pas (56,29 % sur ce lot). Aucun résultat décembre ou réserve dans la sélection.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
