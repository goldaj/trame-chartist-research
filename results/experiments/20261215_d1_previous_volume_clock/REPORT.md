# D1 · Le volume de la fenêtre précédente change les coupes, pas le verdict

| Bras | 2020 (366 j) | 2021 (364 j) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours et amplitudes | 56,873 % | 53,005 % |
| Budget de volume antérieur | 57,581 % | 52,480 % |
| Horloge fixe | 57,198 % | 53,274 % |
| Même coupe, rendements déplacés | 56,549 % | 53,310 % |

Le budget antérieur change les coupes des 700 fenêtres complètes, mais sans gain stable. +0,885 point sur TWIN en 2020 (IC95 % −1,890 à +3,761) puis −3,359 en 2021 (−7,275 à +0,108), sous les deux témoins la seconde année. Brier légèrement meilleur que TWIN les deux années, sans avantage sur le témoin déplacé en 2021. Pas de nouveau seuil ajusté.

[Protocole](PROTOCOL.md) fixé à `5add05904ef405ebd9014a85e02140e9255d4ceb`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. 349 origines TRAIN, 350 fenêtres complètes chaque année, TWIN maintenu ailleurs. Précontrôle UTC et fixtures passés, réserve intacte.