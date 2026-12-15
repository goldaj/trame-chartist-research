# GRAM · Deux motifs équitables à la fin peuvent se décider à des rythmes différents

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Sur 6 561 mots synthétiques, le couple symétrisé `UUDDDUUD` / `UDDUUUDD` oppose un motif à son retournement temporel suivi d’un échange U/D. Ce retournement conserve les distances si on l’applique au mot et au motif ; il échange donc exactement les deux distances. Tous les mots fixes (81) sont neutres. Les assertions portent sur toute la grille.

| Couple | Motif A/B explicitement dominant en fin | A/B certains avant fin | Neutres certains avant fin |
|---|---:|---:|---:|
| Initial | 1 580 / 2 803 | 1 074 / 2 226 | 1 110 |
| Symétrisé | 2 259 / 2 259 | 1 923 / 1 836 | 1 116 |

**La symétrie du verdict ne corrige pas l’horloge.** Pour 3 178 mots, leur mot miroir ferme à un autre pas, jusqu’à trois pas d’écart. Exemple : `UUUUUUDU` ferme au pas 7, son miroir `DUDDDDDD` au pas 5. À la fin la symétrie est exacte, tandis que le filtre « dès que certifié » peut surreprésenter un motif, même uniformément sur la grille. Pour un transfert, mesurer les fréquences par âge et publier comparaison à **âge d’activation constant**, plutôt que croire le seul équilibre terminal.

Pas d’hypothèse que les trajectoires BTC soient distribuées comme la grille. Aucun ajustement, prix ou résultat directionnel. Rejeu `node check.cjs`.
