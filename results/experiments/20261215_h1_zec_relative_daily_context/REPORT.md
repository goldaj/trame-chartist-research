# H1 · Le contexte quotidien ZEC n’améliore pas CUT

Cible BTC/USD Bitstamp, contexte Binance spot ZEC/USDT et BTC/USDT, rapport dérivé entre ces deux dernières paires. Chaque jour BTC/USDT exige 24 clôtures horaires valides, puis seules les séquences sans trou de 21 clôtures communes sont retenues, avec un jour entier de garde. Les lacunes réduisent le support : **5 328 heures** TRAIN, **2 232/4 344** et **3 216/4 415** heures test réellement jointes, CUT inchangé ailleurs. Il ne faut pas gonfler ce support par interpolation ni traiter USDT comme USD.

| Bras | 2021 S1 | 2021 S2 |
|---|---:|---:|
| CUT local | 52,643 % | 54,962 % |
| BTC/USDT seul | 52,604 % | 54,827 % |
| BTC/USDT et ZEC/USDT | 52,673 % | 54,759 % |
| + rangs et signes relatifs | 52,374 % | 54,619 % |
| Relations retardées d’un jour | 52,463 % | 54,824 % |

Le vrai bloc relatif perd 0,270 et 0,344 point, 25/37 puis 28/43 corrections/dégradations. IC95 bloc par rapport à CUT [−0,620 ; +0,048] et [−0,727 ; −0,002] points. La version retardée fait un peu mieux, mais ne relève pas la précision directionnelle du repère sur les deux lots. Aucune réserve ni valeur par cas diffusée.

Rejouer au sein du corpus avec `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py chemin/world_zecusdt_spot_target/check.py répertoire-des-JSON-ZEC chemin/h1_ethbtc_relative_sequence/check.py répertoire-BTCUSDT`. Les loaders et données sont épinglés ; mutation d’une future clôture et repli CUT contrôlés.
