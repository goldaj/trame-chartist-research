# VALID — Les frontières pilotées par CUT élargissent l’oracle H+1 sans dépasser la rotation sur deux ans

| Origines horaires communes | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT local | 56,830 % | 53,807 % |
| Oracle : coupes selon le prix et bornes fixes | 63,204 % | 65,832 % |
| Oracle : + frontières pilotées par CUT | 65,353 % | 68,424 % |
| Oracle : + frontières CUT tournées | 64,942 % | 68,655 % |
| Oracle : quatre découpages | 66,785 % | 70,617 % |

Les frontières pilotées ajoutent 188 et 227 corrections candidates au groupe de base, contre 153 et 247 pour les frontières tournées. Une fois les deux mises dans le même groupe, il reste respectivement 161 et 172 corrections propres à l’expert, 126 et 192 propres au témoin. Les deux objets offrent de la diversité, mais le bras réel ne domine pas le témoin sur deux lots. Ce sont des plafonds à réponse connue; même la meilleure combinaison ne choisit aucun expert en temps réel. Le [rejeu causal d'origine](../20261216_h1_forecast_symbol_conditioned_tokens/REPORT.md) ne dépasse pas CUT de façon répétée. Remplacer les frontières ne suffit pas à reconnaître les jours de gain.

Même score expert reproduit, même masque et repli CUT pour les trous. Rejouer avec `PYTHONPATH=. python check.py frozen.py frozen_parent.py frozen_loader.py`, où `frozen.py` est le [script d'origine épinglé](../20261216_h1_forecast_symbol_conditioned_tokens/check.py). Aucun nouvel ajustement, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
