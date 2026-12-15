# H+1 · Les désaccords décalés ne battent pas les signes seuls

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,683 % | 53,997 % |
| Deux signes sans âge | 56,821 % | 53,974 % |
| Désaccord et âge | 56,591 % | 53,872 % |
| Registre lent déplacé de 6 M5 | 56,851 % | 53,753 % |

Aucune opposition de signe à 0 ou 1 pas entre dernières clôtures. Au-delà, 2 218/2 225 fenêtres comportent une opposition (environ 25 % des heures). Elles n'apportent pas de gain : −0,228 point en 2020 (IC95 % −0,427 à −0,032) puis +0,059 en 2021 (−0,203 à +0,308), sous le témoin sans âge dans les deux cas.

[Protocole](PROTOCOL.md) fixé à `3c6a9727fe0a818e66ac1d1d7857d077447e8970`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. Précision sur le modèle : l'équilibrage est évalué au seuil historique CUT, pas par pondération de classes à l'ajustement. Une assertion de fixture erronée (second registre encore ouvert) a été corrigée avant toute évaluation ; pas de changement de règle ni de métrique. 8 755 origines TRAIN, réserve intacte.