# WORLD · ETH/BTC à H+1 : le petit gain ne se répète pas

Clôtures horaires de la paire spot ETH/BTC, [archives Binance](https://data.binance.vision/?prefix=data/spot/monthly/klines/ETHBTC/1h/), ni ETH/USD ni BTC/USD. 24 ZIP vérifiés par leurs sommes, **7 barres rejetées** pour heure de fin incompatible avec une bougie entière, et aucune fenêtre ne saute une heure manquante. 17 506 clôtures admissibles avant 2022, 8 664 cibles TRAIN 2020, modèle gelé avant 2021.

| Lot | Rendements seuls | Boucle stricte | Boucle libre | Persistance |
|---|---:|---:|---:|---:|
| 2021 S1, 4 291 heures | 51,911 % | 52,031 % | 51,629 % | 48,134 % |
| 2021 S2, 4 375 heures | 53,040 % | 52,728 % | 52,971 % | 47,624 % |

Boucle stricte : 40/35 corrections/dégradations puis 52/66. IC95 du gain [−0,272 ; +0,513] puis [−0,593 ; −0,002] points. Brier pire sur les deux lots (0,250603/0,250061 contre 0,250541/0,249956), donc aucun transfert robuste. N’infère rien sur la directionalité d’ETH/USD ou de BTC/USD : on teste le ratio négocié, à son horloge 24/7.

Exécution : `OPENBLAS_NUM_THREADS=1 python check.py chemin/des-zip-ETHBTC`. Empreintes et agrégats dans metrics.json. Ni valeurs individuelles, ni réserve, ni action de trading.
