# H1-387 FOOTREACT — transfert horaire de la réaction CFTC

[Protocole](../../../research/s3r_exotic/PROTOCOL_387_FOOTREACT.md) · [Code](../../../research/token_grammar/footreact_h1.py) · [Mesures](metrics.json) · [J+1](../20261207_s3r_d1_footreact/REPORT.md)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Prix depuis clôture horaire connue au moment de la disponibilité prudente | 55,670 % |
| Variation CFTC seule | 55,724 % |
| Additif | 55,675 % |
| Interaction | 55,673 % |
| Interaction avec édition précédente | 55,673 % |

43 800 origines, dont 28 321 éligibles et 26 070 ajustables, correspondant à 158 éditions distinctes. Interaction contre CUT −0,042 point (IC95 mensuel [−0,096 ; +0,014]), 232 décisions changées. Même score que le placebo à 230 décisions, pas d'amélioration établie. Le 55,724 % brut du bras CFTC seul n'est pas une validation. Brier de l'interaction 0,245635 contre 0,245642 ; résultat directionnel négatif.

Deux relectures CPU exactes contre le cache déjà qualifié. Aucun accès à la réserve ni nouvel appel. La date de disponibilité prudente n'est pas une observation à la minute de la publication.
