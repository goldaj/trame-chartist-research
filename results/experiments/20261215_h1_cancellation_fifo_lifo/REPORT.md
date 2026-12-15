# H+1 · Délais FIFO et LIFO distincts, sans gain robuste à dates égales

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,683 % | 53,997 % |
| Annuler la plus récente (LIFO) | 56,653 % | 53,782 % |
| Annuler la plus ancienne (FIFO) | 56,715 % | 53,940 % |
| Délais LIFO déplacés, mêmes dates et signes | 56,483 % | 53,748 % |

Les quatre champs de délais diffèrent sur 17 514 des 17 519 heures, sans modifier la date ni le signe d’une annulation, ni le nombre de signes en reliquat. FIFO fait mieux que LIFO et que son témoin déplacé, mais ne bat pas CUT en 2020 et reste derrière les retours seuls en 2021. Brier FIFO meilleur que CUT de 0,000147 en 2021, sans preuve suffisante au seuil natif (IC95 % de BA −0,152 à +0,406 point). La rotation plante un appariement artificiel uniquement au temps d’encodage du token; aucun délai futur n'est rendu disponible à une date passée.

[Protocole](PROTOCOL.md) fixé à `d7f3ab26637c6ef7997d366c739e90db3749d78f`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. 8 755 origines TRAIN, fixtures de préfixe et mutation passées. Aucune réserve ouverte.