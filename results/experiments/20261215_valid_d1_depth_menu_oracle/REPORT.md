# VALID · Les arbres multiplient les réparations possibles, pas les prévisions justes

| Nombre de branches distinctes (avec TWIN de repli pour l'oracle) | Oracle 2020 | Oracle 2021 | Vote 2020 | Vote 2021 |
|---|---:|---:|---:|---:|
| 3 logistiques | 63,364 % | 63,534 % | 54,604 % | 55,570 % |
| 3 séries de 20 arbres | 64,868 % | 62,411 % | 54,867 % | 53,640 % |
| 3 séries de 80 arbres | 74,721 % | 70,352 % | 55,222 % | 50,879 % |
| 9 experts | 77,052 % | 72,282 % | 54,573 % | 52,833 % |

Les arbres rendent possibles 49/32 réparations de plus que les trois logistiques ; en 2021, les séries de 20 arbres n'ajoutent aucune réparation à celles de 80 prises ensemble. En 2021, 24 corrections ne sont offertes que par une seule branche et 14 par deux; un vote ne peut révéler ce choix. Le vote des neuf modifie 29 décisions vs TWIN : neuf réparations et vingt nouvelles erreurs. TWIN seul donne 56,696 % / 55,838 %. Ce contraste est une raison de ne pas confondre élargir le menu et savoir choisir dedans. La représentation et la source sont identiques, donc le résultat ne démontre pas des sources d'information indépendantes.

[Protocole](PROTOCOL.md) fixé à `380b5d394c36790b7938ddbe8c2151de87da515b`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_previous_volume_clock/check.py ../20261215_d1_volume_clock_training_depth/check.py`. Fixture doublon passée et aucun nouveau fit propre, aucune réserve ouverte, aucun nouveau score hors échantillon confirmé.