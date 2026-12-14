# H+1 · Un vote cyclique change le découpage, pas le verdict

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Parmi dix paquets M5 clos, couper au premier triplet où amplitude, volume et étendue votent pour un ordre cyclique. 1 047/1 007 émissions en 2020/21, et 519/513 orientations opposées au mouvement net du triplet. Fixture d’inversion et préfixes vérifiés.

| TRAIN 2017–19, BA | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Orientation du cycle | 56,854 % | 53,768 % |
| Net du triplet | 56,883 % | 53,847 % |
| Dernier signe | 56,866 % | 53,756 % |
| Ordre des amplitudes extrêmes | 56,922 % | 53,767 % |
| Âge | 56,726 % | 53,858 % |

En 2020 le +0,035 point du cycle vient de **trois décisions**, contre un effet plus marqué pour le témoin d’amplitude, sans maintien en 2021. TRAIN proche : cycle 53,836 % en 2021, 18 réparations/16 dommages et borne basse −0,104 point. Ni signal propre à la boucle ni promotion. Pour une suite, contrôler un front de même fréquence et âge sans cycle au lieu de retoucher les seuils sur ce lot. Horloge UTC vérifiée. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Pas de prix ou prévision individuelle, réserve fermée.
