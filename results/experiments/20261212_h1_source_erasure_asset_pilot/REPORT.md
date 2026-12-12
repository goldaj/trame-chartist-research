# H+1 : le découpage multi-actifs ne se transfère pas

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **4 327 origines TRAIN**, premier semestre 2021 ; en MONITOR **3 659 des 4 415 heures** disposent du paquet retardé d’une heure. Même direction BTC/USD Bitstamp, même seuil et même référence. Aucun changement de modèle J+1. Or = PAXG, proxy distinct du contrat Hyperliquid.

| Variante | H+1 apparié | H+1 sur tout MONITOR | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| CUT | 55,039 % | 54,962 % | — |
| Momentum BTC | 54,465 % | 54,486 % | 46 / 67 |
| Paquets tabulaires | 54,356 % | 54,397 % | 46 / 71 |
| Témoin à durée appariée | 54,165 % | 54,239 % | 44 / 76 |
| Retrait de plateforme | **54,356 %** | **54,396 %** | **44 / 69** |

Sur le lot apparié, le découpage perd **0,683 point** contre CUT (IC 95 % par semaines : **−1,295 à −0,075**). Il ne bat pas le tableau en direction et son écart contre le témoin de même durée est compatible avec zéro (−0,277 à +0,691 point). Le Brier est légèrement meilleur que CUT mais moins bon que les témoins momentum, tabulaire et de durée ; il ne valide pas la direction recherchée. Aucun candidat horaire retenu. Le [résultat exploratoire J+1](../20261212_d1_source_erasure_asset_pilot/REPORT.md) a une cible et des agrégats différents, et ne constitue pas un gain à H+1.

Copier le [lecteur](../20261212_h1_source_erasure_asset_preflight/check.py), le [témoin](../20261212_valid_erasure_duration_transfer/check.py) et le [parseur J+1](../20261212_d1_source_erasure_asset_pilot/check.py) auprès du script sous `source_input.py`, `duration_input.py`, `daily_input.py`. Lancer depuis les historiques `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Contrôles de préfixe, clôtures UTC et référence CUT réussis. Statistiques dérivées des données [Binance](https://github.com/binance/binance-public-data), CC BY‑NC‑SA 4.0 selon les [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours ni cas publié, aucune réserve.