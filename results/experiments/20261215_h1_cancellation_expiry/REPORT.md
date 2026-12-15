# H+1 · Expirer les signes modifie le parcours, sans gain robuste

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,683 % | 53,997 % |
| FIFO, expiration si âge >15 min | 56,653 % | 53,872 % |
| FIFO, sans expiration | 56,601 % | 54,012 % |
| FIFO expirant, délais déplacés | 56,662 % | 54,056 % |

L'expiration modifie le nombre d'annulations dans 10 659 fenêtres (60,84 %), et change les dates dans 4 504 des 6 860 fenêtres où ce nombre ne change pas (65,66 %). Le témoin à mêmes frontières et délais déplacés bat cependant le contenu expirant les deux ans. En 2021 la version non expirante corrige 80 décisions, en dégrade 63, mais le gain au-dessus de CUT reste indéterminé (IC95 % −0,048 à +0,451 point). Aucun ajustement du seuil ni promotion du témoin.

[Protocole](PROTOCOL.md) fixé à `b6ca343f4b763a658d247e1cb615a38fbc50bfc8`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. 8 755 origines TRAIN et fixtures de conservation, préfixes et délai passées. Réserve fermée.