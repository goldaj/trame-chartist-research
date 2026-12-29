# Alignement plage-volume H1 — transfert sans confirmation

[Protocole](PROTOCOL.md) préenregistré à `02acdbe3ed9e49023fedaa885189b5debdb17291`. 16/16 SHA, 4 215 TRAIN, 2 × 1 335 TEST, 65 536 couples binaires exhaustifs et 364 préfixes. Les deux replays complets, ~14 et ~13 s (horloge seconde), ont produit exactement `bc1cac838c25d30fcd0a4747510025f5c09814c96a60a740a0a81ecbfa411766`. Les quatre scores LAST/COUNT8 du [parent](../20261229_h1_lag_mismatch_grammar/REPORT.md) sont reproduits exactement (écart max 0). 24 évaluations, 4 reprises et 20 nouvelles. L'alphabet ALIGN et les témoins ROT/REV ont 46 codes réalisables sur 54 nominaux ; les fixtures vérifient l'échange des axes et la réversion. La colonne legalSupport de COUNT8 est limitée au dernier signe synthétique dans cette fixture (les 8 signes de prix ne sont pas exhaustivement énumérés). Ce compteur n'est pas la cardinalité complète de COUNT8.

ALIGN observe 42 codes TRAIN ; 0 puis 1 TEST hors support. Les codes ALIGN diffèrent de ROT/REV/OLDER à 1 281/1 153/1 272 puis 1 269/1 135/1 266 origines ; ce sont des différences de représentation, pas des bascules de décision.

## 2019AugSep (1335 heures)

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs COUNT8 | vs MISMATCH | vs ROT | vs REV |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 54.954 | 0/0 | 0.000 | -0.632 | 0.000 | -0.140 | -0.590 |
| COUNT8 | 55.268 | 4/0 | 0.078 | 0.000 | 0.078 | 0.080 | -0.309 |
| RANGE-COUNT | 54.281 | 6/16 | -1.206 | -1.583 | -1.206 | -0.890 | -1.240 |
| VOL-COUNT | 55.032 | 1/0 | 0.000 | -0.558 | 0.000 | -0.088 | -0.539 |
| MISMATCH | 54.954 | 0/0 | 0.000 | -0.632 | 0.000 | -0.140 | -0.590 |
| ALIGN | 54.681 | 32/37 | -1.308 | -1.527 | -1.308 | -0.855 | -1.185 |
| ALIGN-ROT | 54.069 | 52/61 | -2.060 | -2.469 | -2.060 | 0.000 | -1.536 |
| ALIGN-REV | 54.076 | 71/80 | -2.454 | -2.787 | -2.454 | -1.565 | 0.000 |
| ALIGN-OLDER | 54.525 | 13/19 | -1.097 | -1.448 | -1.097 | -0.678 | -1.026 |
| LEAD | 55.282 | 6/2 | 0.000 | -0.466 | 0.000 | 0.132 | -0.309 |
| LAG | 55.190 | 11/7 | -0.173 | -0.615 | -0.173 | -0.002 | -0.303 |
| MISMATCH-OLDER | 54.954 | 0/0 | 0.000 | -0.632 | 0.000 | -0.140 | -0.590 |

## 2019NovDec (1335 heures)

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs COUNT8 | vs MISMATCH | vs ROT | vs REV |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.019 | 0/0 | 0.000 | -0.157 | 0.000 | -0.766 | -0.647 |
| COUNT8 | 57.022 | 1/1 | -0.149 | 0.000 | -0.074 | -0.798 | -0.640 |
| RANGE-COUNT | 56.603 | 10/16 | -1.055 | -1.060 | -0.962 | -1.397 | -1.264 |
| VOL-COUNT | 56.798 | 0/3 | -0.446 | -0.518 | -0.369 | -1.044 | -0.926 |
| MISMATCH | 56.872 | 0/2 | -0.368 | -0.444 | 0.000 | -0.971 | -0.786 |
| ALIGN | 56.477 | 38/46 | -1.689 | -1.749 | -1.489 | -1.546 | -1.437 |
| ALIGN-ROT | 56.243 | 57/66 | -2.306 | -2.356 | -2.192 | 0.000 | -1.746 |
| ALIGN-REV | 56.345 | 71/79 | -2.035 | -2.039 | -1.825 | -1.608 | 0.000 |
| ALIGN-OLDER | 56.788 | 11/14 | -0.751 | -0.755 | -0.604 | -1.102 | -0.935 |
| LEAD | 56.877 | 2/4 | -0.380 | -0.445 | -0.297 | -0.947 | -0.894 |
| LAG | 56.788 | 3/6 | -0.601 | -0.623 | -0.489 | -0.970 | -0.965 |
| MISMATCH-OLDER | 57.019 | 0/0 | 0.000 | -0.157 | 0.000 | -0.766 | -0.647 |

## Verdict

ALIGN est en retrait aux deux fenêtres (54,681 et 56,477 % contre LAST 54,954 et 57,019 %, 32R/37D puis 38R/46D ; bornes −1,308 et −1,689 pp). Il n'est pas non plus robuste face aux témoins de contenu de même dimension : en novembre–décembre ROT 56,243 et REV 56,345, bornes −1,546 et −1,437 pp. ALIGN-OLDER est meilleur que le vrai sur le second lot, 56,788, mais reste en retrait de LAST. LEAD atteint 55,282 sur le premier lot (6R/2D, borne exactement 0 vs LAST) puis 56,877 sur le second (2R/4D, borne −0,380). MISMATCH-OLDER suit exactement LAST aux deux fenêtres et MISMATCH suit LAST à la première. Pas de confirmation ni de transport ; le transfert H1 de la famille J1 négative n'apporte pas de nouvelle information directionnelle robuste. CUT n'est pas apparié, aucun résultat de rendement ni ouverture de réserve. Ne pas retuner les décalages sur ces fenêtres.

Rejouer : `python run.py trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J`. [Agrégats](METRICS.json).
