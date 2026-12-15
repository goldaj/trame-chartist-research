# H+1 · Les fronts ordinaux changent 93 % des découpes, sans gain établi

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,716 % | 53,997 % |
| Fronts ordinaux | 56,864 % | 53,997 % |
| Fronts fixes | 56,937 % | 53,928 % |
| Même découpe, signes déplacés | 56,796 % | 53,882 % |

Le contenu ordinal devance le témoin aux mêmes frontières les deux années, mais pas la coupe fixe en 2020. En 2021 il égale les retours seuls au centième malgré 104 bascules contre CUT (60 corrections, 44 dégradations). IC95 % du gain contre CUT : −0,145 à +0,240 point en 2020; −0,068 à +0,434 en 2021. Pas de nouveau gain confirmé. Les frontières diffèrent de la coupe fixe sur 8 117/8 760 et 8 113/8 759 origines ; cela ne signifie pas que 93 % des prévisions changent.

[Protocole](PROTOCOL.md) fixé à `11bc326b0ba46253da7ca9e65ba6cab4244f787f`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. SHA et fixtures de causalité/prefixe vérifiés, 8 755 origines TRAIN, réserve intacte.