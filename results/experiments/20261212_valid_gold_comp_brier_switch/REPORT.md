# VALID — Le faible mieux au Brier vient des scores qui gardent leur signe

[Protocole](PROTOCOL.md) 058b052. Rejeu du [pilote](../20261212_d1_gold_inflation_compensation/REPORT.md) avec le présent script, sans changement du fit. Différence de Brier = primaire moins TWIN, contributions exprimées sur **tous** les 350 jours.

| Cellule | Jours | Contribution Brier ordinaire | Contribution Brier équilibré |
|---|---:|---:|---:|
| Décision inchangée | 293 | −0,001396 | −0,001418 |
| Bascule | 57 | +0,000792 | +0,000798 |
| Dont réparations | 22 | −0,001408 | −0,001414 |
| Dont dégradations | 35 | +0,002200 | +0,002212 |
| Total | 350 | −0,000604 | −0,000620 |

IC descriptif mensuel du total ordinaire [−0,00245 ; +0,00120]. Le mieux absolu minime vient de la confiance des décisions non basculées et survit au changement de poids, mais l'intervalle couvre zéro. Même décomposer en réparations/dégradations ne constitue ni une règle opérable ni une mesure de calibration seule (Brier dépend aussi de la résolution). Ne pas promouvoir le signal directionnel. Réserve fermée.