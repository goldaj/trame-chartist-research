# VALID H+1 — Le gain d’amplitude tient sous une double garde d’une heure

Les deux grammaires et le compteur de 90 jours sont comparés sur les mêmes heures. En garde double, l’encodeur lit le dernier token une heure plus ancien et les deux bras attendent aussi une heure de plus avant d’apprendre le résultat. Les traits de forme OHLCV restent nominaux ; les décisions directionnelles de CUT restent identiques. Ce stress ne mesure donc pas l’arrivée de toute la chaîne en production.

| Période | Grammaire | Gain de token vs compteur nominal | Gain sous double garde [IC95 %] |
|---|---|---:|---:|
| 2018–19 (17 520 h) | Mouvement | +2,54 points | +2,67 [1,13 ; 4,50] |
| 2018–19 | Récurrence | +2,46 points | +2,55 [1,09 ; 4,34] |
| 2020–21 (17 518 h) | Mouvement | +2,16 points | +2,19 [0,67 ; 4,02] |
| 2020–21 | Récurrence | +2,36 points | +2,21 [0,68 ; 4,04] |

La modification du gain top-1 d’un délai à l’autre est incertaine dans les quatre cas. La log-loss de la grammaire reste meilleure que celle du compteur à chaque délai, bien que l’avantage ancien recule d’environ 0,00274 sous double garde. Les chiffres directionnels sont ceux de CUT : **57,27 % et 55,31 %** sur les lots locaux.

**Distinction importante :** dans [le stress natif](../20261215_h1_preq_token_receipt_stress/REPORT.md), la garde réduisait le gain vs modèle figé de la tête conjointe qui décidait aussi du sens. Ici on garde CUT en direction et on compare le gain d’amplitude au compteur retardé pareillement ; ce sont deux tests différents. La garde ne prouve pas une latence mesurée et le gain n’est pas une validation directionnelle sur une période indépendante. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
