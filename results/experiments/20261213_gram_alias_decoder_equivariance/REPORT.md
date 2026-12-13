# GRAM · Un renommage peut changer le score sans ajouter d’information

[Protocole avant analyse](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`. Trois colonnes, 12 observations TRAIN, 4 TEST sources synthétiques. Standardisation TRAIN seule et résolution directe de Ridge. Les nombres sont des différences absolues de scores, pas des écarts de précision.

| Contrôle | Écart maximal de score | Interprétation |
|---|---:|---|
| 48 permutations signées, pénalité isotrope | 5,6×10⁻¹⁷ | Alias pour ce décodeur |
| Même permutation, pénalité anisotrope gardée en position | 0,07211 | 40/48 renommages changent le score |
| Pénalité anisotrope transportée avec les colonnes | 5,6×10⁻¹⁷ | L’alias revient |
| Mélange inversible de deux colonnes, Ridge isotrope | 0,01844 | Même information, géométrie modifiée |
| Décalage de la première colonne dans chaque partition | 0,12915 | Association au support modifiée, marges conservées |

Extension du contre-exemple [SHEARWORD](../20261208_s3r_d1_shearword/REPORT.md) : l’identité doit être testée au niveau des colonnes et du décodeur, y compris normalisation et poids. Une différence due à une pénalité volontairement renommée ou à un mélange inversible n'est pas la preuve d'une source indépendante. Le décalage circulaire est un contrôle de fixture uniquement et ne serait pas une jointure causale du marché s’il avançait des entrées futures. Aucun marché, aucune réserve.