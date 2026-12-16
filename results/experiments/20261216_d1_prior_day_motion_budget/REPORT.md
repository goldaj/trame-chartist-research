# J+1 — Dépenser le budget de la veille ne donne pas une meilleure frontière

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Signe du jour | 57,765 % | 51,751 % |
| Tiers de dépense sans signe du résidu | 56,520 % | 51,592 % |
| + signe du résidu après la vraie atteinte | 56,843 % | 51,098 % |
| + signe après un point déphasé | 56,843 % | 51,044 % |

Atteinte observée sur 181/366 et 184/365 jours. Le résidu change face au témoin sur 94 et 83 origines, mais score identique en 2020, +0,054 point face au témoin en 2021 et −4,600 points face à TWIN cette année-là. Face au tiers sans signe : +0,323 [−2,303 ; +2,646] puis −0,494 [−3,902 ; +2,326] point. Brier meilleur que le tiers seul deux fois, mais pas de gain reproduit face au signe du jour, et point 2021 sous TWIN. Aucun seuil proche de l'objectif : ne pas promouvoir. Les bras au même BA 2020 modifient des décisions différentes (35/36 et 37/38 réparations/dégradations).

1 075 origines d'initialisation et fenêtres test toutes présentes. Précontrôle UTC sur trois dates et fixture de franchissement/non-franchissement passés. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis la racine des données gelées, chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.