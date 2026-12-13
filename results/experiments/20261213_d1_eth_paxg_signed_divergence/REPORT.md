# J+1 · Flux ETHBTC et PAXG, opposition quotidienne

Sur **351 jours communs**, **56,711 %** pour l'opposition pondérée contre **56,477 % TWIN**, +0,234 point, IC mensuel **[−1,383 ; +1,622]**. **184** activations, **9** directions changées (5 réparations, 4 erreurs nouvelles). L'écart reste compatible avec zéro. Le contraste entre amplitude et signe sur le même masque est **+5,234 points** [ +0,535 ; +9,584 ], mais parce que le témoin signe tombe à **51,477 %**. Préserver la marge TWIN fait bien mieux que de la surajuster à ce signe.

| Bras sur mêmes dates | Précision équilibrée |
|---|---:|
| TWIN | 56,477 % |
| Différence de flux seulement en opposition | 56,711 % |
| Différence sans garde | 56,740 % |
| Signe simple, même masque | 51,477 % |
| PAXG retardé, même masque | 57,047 % |
| Deux flux additifs sans garde | 51,740 % |

Le témoin PAXG retardé ne change que **deux** jours et les corrige tous deux ; sa borne descriptive inférieure vs TWIN est zéro. Aucune promotion. La différence sans garde affiche 59,656 % au second semestre mais seulement 53,763 % au premier, et l’ensemble 56,740 %. Pas de nouveau repère. [H+1](../20261213_h1_eth_paxg_signed_divergence/REPORT.md) et J+1 se fondent en partie sur les mêmes données d'entrée et ne font pas deux réplications.

**104 jours TRAIN**, fenêtres roulantes de 48 heures, fin une heure avant la vraie origine, garde de réception simulée, aucune identité avec l'or spot. Précontrôle UTC, SHA, deux replays identiques et réserve fermée. `OPENBLAS_NUM_THREADS=1 python run.py archives_ETHBTC archives_PAXG archive_twin.npz` (NumPy). [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).