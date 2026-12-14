# VALID · Le contexte des désaccords ne transfère pas de 2020 à 2021

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Règle figée sur 2017–19 | 2020 (366 jours) | 2021 (365 jours) |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Nombre de votes | 56,652 % | 55,698 % |
| Identité des experts en désaccord | 56,461 % | 53,156 % |
| Identité + signe de TWIN + distance au seuil | **57,218 %** | **53,129 %** |
| Vote majoritaire | 56,329 % | 55,698 % |

La règle enrichie a trois cellules admises en TRAIN, trouve 54/57 puis 34/35 désaccords avec historique suffisant, et change 34 puis 27 décisions (20/14 réparations/dégradations, puis 9/18). Son avantage 2020 ne se distingue pas des témoins : 31,05 % des rotations appariées font au moins aussi bien. Le nombre de votes ne valide aucune cellule et laisse TWIN intact. L’identité seule gagne une correction brute en 2020 tout en aggravant le score équilibré. Le moteur peut choisir à chaque origine, mais ce contexte n’identifie pas des corrections stables. Pas de nouveau seuil sélectionné, pas d’accès à la réserve. Rejeu avec les quatre entrées épinglées du [diagnostic des experts](../20261214_valid_d1_sparse_legacy_pack/REPORT.md).