# D1 · Le délai des annulations ne surpasse pas TWIN

| Bras | 2020 (366 j) | 2021 (364 j) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours et amplitudes | 57,847 % | 52,456 % |
| LIFO : annulation la plus récente | 56,904 % | 52,468 % |
| FIFO : annulation la plus ancienne | 54,778 % | 51,075 % |
| LIFO déplacé, mêmes dates et signes | 56,077 % | 53,029 % |

Les quatre champs diffèrent sur 711/715 fenêtres complètes mais les dates d'annulation et le nombre de signes ouverts sont identiques. Contrairement à H+1, LIFO devance FIFO sur les deux années, sans gain robuste contre TWIN. En 2021 LIFO donne néanmoins un meilleur Brier (0,24852 contre 0,24999 pour TWIN), avec 23 réparations contre 35 nouvelles erreurs au seuil. Pas de modification de seuil après lecture. La rotation porte sur la lecture de fenêtre close, pas sur les décisions passées.

[Protocole](PROTOCOL.md) fixé à `3ff60f81c7a31f8241672de683500ee0e15b65bc`, [mesures et IC](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. 356 cas TRAIN, repli TWIN ailleurs. Précontrôle UTC et fixtures passés. Réserve ouverte : aucune.