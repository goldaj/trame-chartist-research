# D1 · Expirer de vieux signes dégrade la précision

| Bras | 2020 (366 j) | 2021 (364 j) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours et amplitudes | 57,847 % | 52,456 % |
| FIFO expirant (>3 h) | 54,898 % | 51,601 % |
| FIFO sans expiration | 55,961 % | 52,468 % |
| FIFO expirant, délais décalés | 55,311 % | 52,736 % |

Sur 715 fenêtres complètes, le nombre d'annulations change sur 245, et les dates changent sur 165 des 470 fenêtres restantes. L'expiration fait moins bien que la version sans limite et le témoin aux mêmes dates les deux années. En 2021, elle est à −4,238 points de TWIN (IC95 % −8,227 à −0,640), 20 corrections et 35 dégradations ; Brier pratiquement stable. Ce test n'abandonne pas les grammaires à mémoire courte par principe : il infirme cette règle, ce seuil d'âge et cette représentation à cohortes identiques.

[Protocole](PROTOCOL.md) fixé à `188e6829d2b5628fc23b8f4746138ecc9d8cc7cc`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. 356 cas TRAIN, repli TWIN ailleurs. Précontrôle UTC, conservation et mutations synthétiques vérifiés. Aucune réserve ouverte.