# J+1 — Le flux acheteur de PAXG ne bat pas TWIN

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 16 archives horaires spot PAXG/USDT de [Binance Data Vision](https://github.com/binance/binance-public-data), cinq mêmes exclusions d'horloge que [le pilote horaire](../20261212_h1_paxg_trade_flow_freshness/PREFLIGHT.md), fenêtres de 24 h se terminant une heure avant la vraie clôture BTC. **365 jours cibles en 2021**, 351 couverts et 14 en repli ; 90 jours avec sources valides pendant TRAIN, en dehors de l'embargo. Empreinte Bitstamp et repère TWIN intégral à 54,521 % sur 1 826 jours reproduits. Une collision de nom dans l'assemblage de deux fenêtres a arrêté le premier lancement avant fit, corrigée sans changement de protocole.

| Ajout à TWIN | Précision équilibrée | Δ TWIN (IC95 % par mois) | Brier | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| Aucun | 55,698 % | — | 0,249911 | — |
| Solde acheteur et changement de solde entre demi-journées | 54,868 % | −0,829 [−3,812 ; +2,192] pt | 0,248877 | 9 / 12 |
| Activité seule | 54,458 % | −1,239 [−4,823 ; +2,355] pts | 0,249103 | 29 / 35 |
| Prix PAXG seul | 53,237 % | −2,460 [−5,524 ; +0,582] pts | 0,250009 | 15 / 24 |
| Flux retardé de 7 jours | 55,430 % | −0,267 [−1,119 ; +0,606] pt | 0,249912 | 3 / 4 |

Brier brut un peu meilleur pour le flux, pas de gain directionnel, et le témoin retardé préserve davantage la BA. Ni nouvelle grammaire validée ni portée sur l'or physique : le flux provient d'une paire PAXG/USDT, dont l'historique ne précède pas sa cotation. Ne pas s'appuyer sur ce lot pour réoptimiser la fenêtre. Rejeu avec le [module de référence](../20261212_valid_twin_reference_replay/REPORT.md) en `twin_input.py`, `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py` depuis la racine des entrées gelées. Aucun accès réservé ou cas individuel.