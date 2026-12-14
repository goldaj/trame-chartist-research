# H+1 · Un extrême de la corde peut reculer, mais pas les deux ensemble

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 5 133/5 071 émissions sur 2020/21, aucun recul simultané des deux extrêmes. **Ce zéro n’est pas qu’empirique :** quand la pente augmente, le résidu des points anciens diminue d’autant plus que leur date est tardive. Sur ces points le maximum peut se déplacer vers le passé, le minimum seulement vers le futur, avec choix du premier en cas d’égalité. Un nouveau point intérieur est le plus tardif et ne peut pas produire un recul. Une pente en baisse renverse ces rôles. Une neutralité « deux reculs » est donc redondante à géométrie exacte.

| TRAIN 2017–19, BA | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | **53,813 %** |
| Extrême qui recule | 56,846 % | 53,677 % |
| Net du mot | 56,795 % | 53,802 % |
| Dernier signe | 56,738 % | 53,780 % |
| Asymétrie | 56,799 % | 53,722 % |
| Âge | **56,960 %** | 53,769 % |

32 réparations/30 dommages puis 28/40 pour la variable de recul. Bornes basses −0,140/−0,285 point, entraînement proche également sous CUT. Distinction structurelle, pas d’avantage directionnel. UTC, réflexion et préfixe vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, cas individuel ni accès à la réserve.
