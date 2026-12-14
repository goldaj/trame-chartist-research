# J+1 : le jeton joint stablecoin ne bat pas TWIN

355 jours WARM complets, 357/364 jours MONITOR complets ; TWIN inchangé sur les sept autres. Pas de modification de la cible ni d'ouverture de la réserve.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| TWIN | 55.838 % | 0 / 0 | 0.24999 | 0.00 |
| factor | 53.217 % | 58 / 66 | 0.25560 | -6.63 |
| btc_eth_block | 52.558 % | 64 / 74 | 0.25939 | -6.56 |
| joint | 50.091 % | 66 / 85 | 0.26397 | -8.77 |
| peg_shuffled | 52.558 % | 66 / 76 | 0.26372 | -7.24 |
| shrunk | 51.704 % | 63 / 76 | 0.26329 | -7.00 |

Le joint change 53 décisions par rapport au produit des facteurs. Il est sous le témoin à troisième signe permuté et sous TWIN. Allonger la fenêtre à 355 jours avec un autre troisième marché ne suffit donc pas à sauver **ce** code joint. Cela ne permet pas d'isoler l'effet de la durée ni de conclure sur l'or ou les déviations du peg mesurées autrement. Les 72 empreintes des archives publiques Binance (BTCUSDT, ETHUSDT et USDCUSDT 2020–21) sont dans [metrics.json](metrics.json). [Protocole](PROTOCOL.md) · [Code](replay.py).
