# H+1 — La taille moyenne des transactions ne bat pas CUT

| Précision directionnelle équilibrée BTC/USD | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| CUT local | 52,64 % | **54,95 %** |
| Nombre d’exécutions par heure | **53,50 %** | 53,99 % |
| Volume par heure | 52,91 % | 54,20 % |
| Taille moyenne d’une transaction, contraste court/long | 52,89 % | 54,65 % |
| Recalibration sans source | 52,89 % | 53,99 % |

Le candidat gagne **0,25 point** au premier semestre [−0,45 ; +1,03], puis perd **0,30 point** [−1,26 ; +0,85]. Il ne bat pas les deux composantes séparées sur les deux lots, et le débit d’exécutions, meilleur au premier semestre, est moins bon que CUT au second. L’évaluation sur support commun donne la même conclusion (4 241/4 344 puis 4 338/4 416 h). Aucun indicateur de taille d’ordre ou d’identité de participant n’a été inféré du nombre d’exécutions.

Archives officielles Binance BTC/USDT 2020–21 vérifiées, sept clôtures atypiques et les trois reprises partielles connues écartées avant construction des fenêtres. La cible est BTC/USD Bitstamp, sans prix Binance en entrée. Une heure de garde, tests par troncature, aucun accès à la réserve ni données individuelles exportées. Rejeu : `PYTHONPATH=. python check.py base.py dossier_BTCUSDT` sous verrou H1, un fil. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
