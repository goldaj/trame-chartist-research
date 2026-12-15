# J+1 — La réponse la plus récente aide le routeur à éviter une partie du recul
À chaque prévision, le routeur choisit, parmi TWIN, déplacement seul et vote horaire, celui qui a le meilleur Brier sur les 28 réponses déjà closes. Il a changé d’expert **50 fois en 2020 et 58 fois en 2021** ; il n’était pas limité à des blocs fixes.

| Précision directionnelle équilibrée | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Sélecteur après chaque clôture | **58,133 %** | 55,616 % |
| Sélecteur aux réponses vieilles de 7 jours supplémentaires | 58,113 % | 53,156 % |
| Moyenne fixe des probabilités | 57,811 % | 53,450 % |

En 2021, le sélecteur récent fait **+2,46 points** face au témoin à retours retardés, mais reste **−0,08 point** sous TWIN, avec 10 réparations et 10 nouvelles erreurs ; son Brier est aussi moins bon que celui de TWIN (0,25081 contre 0,24991). En 2020, le témoin retardé est presque à égalité et le meilleur expert fixe est à 58,647 %. Le résultat est compatible avec un intérêt à apprendre vite dans certains régimes, pas avec une amélioration répliquée ni une règle stable pour choisir la bonne grammaire.

Oracle à réponses connues : 69,219 % / 63,039 % sur ce menu, à ne pas confondre avec les prédictions. Mutations de réponse et garde UTC vérifiées. Rejeu un fil sous verrou D1 : `PYTHONPATH=. python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Experts](../20261215_d1_minute_ordinal_displacement_conflict/REPORT.md). Réserve fermée.
