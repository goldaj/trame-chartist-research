# D1 · Le premier passage ne renseigne pas assez sur le lendemain

| Bras | 2020 (366 j) | 2021 (364 j) |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Retours seuls | 57,847 % | 52,456 % |
| Dates de chute/rebond | 56,108 % | 51,906 % |
| Présence du franchissement, sans date | 57,789 % | 52,785 % |
| Dates avec inversion des pas par bloc | 57,082 % | 49,940 % |

Changer les pas modifie les dates de franchissement sur 711 des 715 fenêtres disponibles. Malgré cette information temporelle riche, le bras daté reste sous le bras sans date sur les deux années. En 2021 il corrige 14 décisions et en dégrade 28, pour −3,933 points vs TWIN (IC95 % −6,374 à −1,707). Le bras présence sans date ne bat pas TWIN en 2021 non plus. Le résultat ne généralise pas à tous les seuils possibles et aucun n'a été retouché après observé.

[Protocole](PROTOCOL.md) fixé à `03748bcd81f88e609cfd18d7d4d22b64dffb68fa`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py`. UTC, collision et mutations testés, 356 cas TRAIN et réserve fermée.