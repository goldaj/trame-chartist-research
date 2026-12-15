# H+1 · Conserver le volume exact ne donne pas une meilleure direction

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,683 % | 53,997 % |
| Report de l’excédent | 56,865 % | 53,836 % |
| Remise à zéro | 56,911 % | 53,840 % |
| Même découpe et multiplicité, retours déplacés | 56,866 % | 53,723 % |

Le report modifie la liste date/multiplicité sur 7 690 et 8 006 heures (89,59 % des deux années) et conserve exactement la masse dans toutes les fenêtres contrôlées. Il ne bat pas la remise à zéro sur l'une ou l'autre année; ses écarts contre CUT restent compatibles avec zéro (IC95 % −0,148 à +0,230 et −0,237 à +0,287 point). Référence à retours seuls supérieure en 2021. Distinguer identité de découpe et changements effectifs : le report change 80 et 126 décisions vs CUT, pas 15 696. Lecture du volume M5 en base, aucun intrabougie reconstruit.

[Protocole](PROTOCOL.md) fixé à `43ac25e74690c7850e54a36282c3d53096940b0b`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. Fixtures passées, 8 752 origines TRAIN, réserve intacte.