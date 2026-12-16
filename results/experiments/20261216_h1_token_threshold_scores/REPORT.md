# H+1 · Le ratio améliore les probabilités à chacun des trois seuils d’amplitude

| Brier cumulatif, plus bas = mieux | 2020, 8 689 h : direct → ratio | 2021, 8 760 h : direct → ratio |
|---|---:|---:|
| Premier quartile (vs les trois autres) | 0,19358 → 0,19126 | 0,14095 → 0,14009 |
| Moitié inférieure | 0,22678 → 0,22265 | 0,23373 → 0,23062 |
| Trois quarts inférieurs (vs quart supérieur) | 0,13427 → 0,13048 | 0,20567 → 0,20016 |
| Moyenne des trois | **0,18488 → 0,18146** | **0,19345 → 0,19029** |

Les trois intervalles par blocs mensuels sont sous zéro les deux années (comparaisons descriptives, sans correction multiple ; la première borne de 2020 frôle zéro). Le gain de score ordonné est de **1,85 % et 1,63 %**. Le modèle à ratio retardé d’une semaine perd aux six mêmes comparaisons. Le biais signé moyen ne s’améliore pas partout ; par exemple il monte de +0,03 à +1,57 point sur le premier quartile de 2020. L’amélioration n’est donc pas synonyme d’une calibration parfaite.

La distance du mode au quartile réel baisse légèrement, de 0,986→0,946 et 0,974→0,969 quartile, même quand l’exactitude brute baisse en 2021. Rejouer sans apprendre après la clôture conserve quasiment tout le gain de score probabiliste. Aucun changement de signe CUT, aucun nouveau réglage, réserve intacte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Rejeu parent](../20261216_h1_token_ratio_cdf/REPORT.md).
