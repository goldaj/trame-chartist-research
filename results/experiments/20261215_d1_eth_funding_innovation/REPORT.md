# D1 · Le funding ETH réglé ne bat pas TWIN pour prévoir BTC

| Bras | S1 2021 (181 j) | S2 2021 (183 j) |
|---|---:|---:|
| TWIN | 56,92 % | 54,81 % |
| Retours BTC seuls | 50,81 % | 54,03 % |
| Niveaux funding | 50,81 % | 54,03 % |
| Surprise de funding | 51,37 % | 53,50 % |
| Surprise deux règlements plus ancienne | 48,60 % | 54,60 % |

Les niveaux donnent le même score que les retours seuls. La surprise améliore le premier semestre de 0,56 point face aux retours seuls, mais reste en dessous de TWIN de 5,55 points (IC95 % −9,74 à −1,51). Au second semestre elle est sous le comparateur retardé. Le règlement ne représente pas une anticipation de funding avant sa date. Pour le témoin plus ancien, la référence utilise deux règlements au lieu de quatre : c'est un contrôle de disponibilité, pas une ablation strictement à longueur égale.

[Protocole](PROTOCOL.md) fixé à `ca6d5578dd3955998ef5d4e1b7482877bf6d2843`, [mesures, IC et empreintes](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py DOSSIER_ETHUSDT_FUNDING`. 355 origines TRAIN, 177/180 fenêtres éligibles, repli TWIN ailleurs. Précontrôle UTC, délai et mutation future vérifiés. Aucune réserve ouverte.