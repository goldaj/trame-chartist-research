# Quantiles : réserver le signe évite de confondre hausse et baisse dans un même symbole

Sur **5 776** calibrations synthétiques de 7 observations entre −4 et +4, un quantile global encode parfois des valeurs de signes stricts opposés avec le même symbole. Un alphabet de même taille qui réserve un symbole à zéro et divise le reste entre amplitudes positives et négatives élimine ces ambiguïtés.

| Alphabet | Calibrations avec une collision +/− | Collisions 0/non-0 | Collisions entre valeurs de même signe |
|---|---:|---:|---:|
| 5 symboles globaux | 1 592 | 11 290 | 28 962 |
| 5 symboles signés | 0 | 0 | 33 480 |
| 9 symboles globaux | 1 026 | 6 882 | 17 096 |
| 9 symboles signés | 0 | 0 | 16 060 |

Le coût est visible en alphabet court : avec 5 symboles, on protège la direction mais fusionne davantage d’amplitudes à direction égale. À 9 symboles, ce coût ne se retrouve pas sur cette grille. Les comptages portent sur toutes les paires dans chaque calibration, pas sur des journées ni sur la direction future. Le signe exact est utile si la colonne est un rendement, pas automatiquement pour une mesure positive comme une amplitude. Sur marché, le contrôle pertinent serait rang global contre rang signé à mêmes colonnes et budget, état manquant si une classe n’existe pas en TRAIN, sans privilégier une année après test. Aucune réserve ni score BTC. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs`.
