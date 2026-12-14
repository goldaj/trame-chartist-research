# Occupation équilibrée H+1 : trois cas apportent un signe différent en 2020, vingt en 2021

| Année | Fenêtres closes | Retour simple | Deux côtés | À temps égal | Aires non nulles | Différences vs extrêmes, même front |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 8 753 / 8 760 | 5 385 | 2 137 | 908 | 156 | 3, 3 semaines |
| 2021 | 8 735 / 8 759 | 5 015 | 1 891 | 676 | 185 | 20, 14 semaines |

Aucune divergence n’est une inversion stricte : l’aire ou le témoin passe à zéro. Le filtre horaire ouvre des centaines de fronts mais le contenu qui ne s’explique pas par les extrêmes ne passe pas le minimum préalable de **30 cas sur 8 semaines par année**. On écarte donc un ajustement sur ce seul résidu, sans préjuger d’un autre usage du découpage. Seules les origines de CUT ont été lues, pas les cibles ni les scores. La quantification utilise la médiane des amplitudes non nulles du passé avant 2020, garde d’une heure sur les bougies.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 CUT_NPZ`. Inputs vérifiés, aucune réserve ouverte, aucun nouveau fit.