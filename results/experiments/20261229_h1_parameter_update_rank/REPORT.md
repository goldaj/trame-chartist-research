# H+1 · Rang d'innovation de paramètre : six variantes sans aucune décision nouvelle

[Protocole](PROTOCOL.md) fixé au commit `3d1ad53146d777237dbd2fec8f5512651a369d02`. 16 SHA, 512 fixtures, 4 608 préfixes, 134 discordances finales MAG/SURP, parité avec le J1. Deux replays identiques, 8 721 TRAIN puis 1 425 + 1 425 DEV (amorce38h). Support distinct des lots précédents à 25h.

| Fenêtre | Bras | BA % | Borne basse vs LAST (pp) | Réparation / nuisance vs LAST | NLL | Non vus |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54.965 | 0.000 | 0/0 | 0.688736 | 0 |
| 2019AugSep | COUNT8 | 55.033 | 0.000 | 1/0 | 0.689777 | 0 |
| 2019AugSep | SURP | 54.965 | 0.000 | 0/0 | 0.689402 | 0 |
| 2019AugSep | RATE | 54.965 | 0.000 | 0/0 | 0.688702 | 0 |
| 2019AugSep | MAG | 54.965 | 0.000 | 0/0 | 0.689001 | 0 |
| 2019AugSep | JOINT | 54.965 | 0.000 | 0/0 | 0.690107 | 0 |
| 2019AugSep | LAG | 54.965 | 0.000 | 0/0 | 0.688523 | 0 |
| 2019AugSep | ROT | 54.965 | 0.000 | 0/0 | 0.688311 | 0 |
| 2019NovDec | LAST | 56.995 | 0.000 | 0/0 | 0.683457 | 0 |
| 2019NovDec | COUNT8 | 56.852 | -0.292 | 0/2 | 0.683273 | 0 |
| 2019NovDec | SURP | 56.995 | 0.000 | 0/0 | 0.684295 | 0 |
| 2019NovDec | RATE | 56.995 | 0.000 | 0/0 | 0.682805 | 0 |
| 2019NovDec | MAG | 56.995 | 0.000 | 0/0 | 0.683456 | 0 |
| 2019NovDec | JOINT | 56.995 | 0.000 | 0/0 | 0.686027 | 0 |
| 2019NovDec | LAG | 56.995 | 0.000 | 0/0 | 0.683535 | 0 |
| 2019NovDec | ROT | 56.995 | 0.000 | 0/0 | 0.683235 | 0 |

Les six bras de paramètres (SURP, RATE, MAG, JOINT, LAG, ROT) reproduisent exactement les décisions LAST sur 2 850 origines exploratoires. Les codes MAG ne sont pas constants ni identiques : divergences SURP164/135, RATE551/551, ROT261/244, LAG569/609 sur chaque fenêtre. Toutes les cellules nominales des six enrichissements ont du support TRAIN. L'absence de bascule n'est donc pas un défaut d'alphabet. COUNT8 change seulement une décision favorable puis deux défavorables. Les probabilités de RATE améliorent légèrement NLL dans les deux fenêtres (0,688702 vs0,688736 puis0,682805 vs0,683457), ROT aussi, sans preuve directionnelle ; MAG aggrave la première et reste quasi identique dans la seconde. La variation de poids de mise à jour n'apporte pas de décision utile confirmée, même après transport de J1. Ne pas régler le seuil pour forcer des bascules.

Aucune promotion ; CUT 55,308 % uniquement descriptif, aucun gain à 60 % confirmé, réserve 2022–26 fermée. [Code](replay.py) · [Agrégats](metrics.json).
