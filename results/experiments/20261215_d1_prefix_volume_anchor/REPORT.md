# D1 · Le volume ne rend pas les franchissements plus prédictifs

| Bras | 2020 (366 j) | 2021 (364 j) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours et amplitudes | 57,847 % | 52,456 % |
| Ancre pondérée par volume | 57,820 % | 52,163 % |
| Ancre équipondérée | 57,878 % | 51,918 % |
| Volumes déplacés de 6 h | 57,317 % | 52,163 % |

L'alignement du volume avec les prix ne bat jamais les retours seuls. En 2021 il égale exactement le témoin déplacé en BA, mais pas décision par décision : 15 réparations et 28 dégradations contre 13 et 26 pour le témoin. Écart vs TWIN +1,124 points (IC95 % −2,207 à +5,014) puis −3,676 (−7,283 à −0,606). Ce proxy pondère un chemin relatif à partir de bougies, pas les transactions individuelles d'un VWAP réel.

[Protocole](PROTOCOL.md) fixé à `82d17b79e44ba878567078748884b5922a842e12`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. 356 cas TRAIN et 358/357 origines avec fenêtre, TWIN maintenu ailleurs. Précontrôle UTC et fixtures passés, réserve intacte.