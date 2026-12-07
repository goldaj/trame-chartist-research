# D1-305 FOURIERMAP — base non linéaire sur mêmes entrées

[Protocole](../../../research/s3r_d1/PROTOCOL_305_FOURIERMAP.md) · [Code](../../../research/token_grammar/fouriermap_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| 12 champs directs | 51,944 % |
| 24 projections linéaires | 52,105 % |
| 24 coordonnées cosinus/sinus | 53,402 % |

Sur 1 826 origines, le décodeur sin/cos change 229 décisions et récupère descriptivement 1,297 point contre le témoin linéaire (IC95 mensuel [−0,822 ; +3,373]), mais reste à −1,119 point face à TWIN (IC95 [−2,671 ; +0,365]). Brier 0,247982 contre 0,247736. La projection utilise les mêmes 12 premiers vecteurs dans les deux bras à 24 colonnes et une échelle de sortie 1/√12 ; le nombre de colonnes ne garantit pas la même capacité ni la même pénalisation effective.

Tests d'unité, lacune, disponibilité et ajustement TRAIN seul ; deux relectures CPU identiques. Aucun tuning après résultat, réserve fermée.
