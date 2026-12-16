# J+1 · Un déséquilibre réparti dans la journée ne bat pas TWIN

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,65 % | 55,70 % |
| Déséquilibre sur 24 h, sans retirer de bloc | 57,02 % | 55,14 % |
| Robustesse aux retraits d’un bloc contigu, réappris | 56,70 % | 54,04 % |
| Même grammaire, figée | 56,93 % | 53,70 % |
| Témoin : six heures intercalées retirées | 57,02 % | 55,14 % |

L’option contiguë reconnaît **112/108 journées robustes**, le témoin **113/106**. Ils ne détectent pas les mêmes : **61 et 66 tokens** diffèrent, mais cela ne change que **1 et 10 décisions**. Contre TWIN, le bras contigu réappris fait 8 corrections et 6 torts en 2020, puis zéro correction et 6 torts en 2021. Écart 2021 : −1,66 point (IC apparié par mois −2,95 à −0,54 point). Une amélioration minime de Brier face à TWIN en 2021 (0,24976 vs 0,24991) n’est pas une amélioration de direction et le témoin fait mieux en Brier (0,24946).

La fixture sépare une impulsion contiguë et la même impulsion dispersée, mais cela ne suffit pas à valider un signal sur le marché. Précontrôle UTC (dont deux jours de changement d’heure) et mutation des réponses futures réussis. Aucun accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande depuis les entrées épinglées : `PYTHONPATH=. python check.py frozen_loader.py`.
