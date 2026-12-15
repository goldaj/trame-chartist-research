# D1 · Les excursions ordonnées ne donnent pas de gain sur le lendemain

| Bras | 2020 (366 j) | 2021 (364 j) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours et amplitudes | 57,847 % | 52,456 % |
| Extrema | 57,464 % | 52,761 % |
| + chutes et rebonds ordonnés | 56,579 % | 52,211 % |
| + traits ordonnés, pas inversés par bloc | 57,464 % | 53,054 % |

Les excursions composées correspondent au calcul brut, et inverser les blocs change les traits sur 714 des 715 fenêtres disponibles. Le bras ordonné reste toutefois sous le témoin et sous TWIN les deux ans. En 2021, l'écart de −3,628 points vs TWIN (IC95 % −7,363 à −0,445) indique que cette lecture est nuisible dans cet essai. Les extrema qui ne codent pas l'ordre sont meilleurs, mais ne battent pas non plus TWIN en 2021. Pas de réglage de seuil après lecture.

[Protocole](PROTOCOL.md) fixé à `127094995e205c87c6fbcf8771b92a3712d4d6f8`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. Précontrôle UTC et fixtures passés, 356 origines TRAIN, réserve intacte.