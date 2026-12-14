# J+1 · Le gain du rang 168 h en 2020 s’inverse en 2021

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit et test | TWIN | Fixe | Rang 24 h | Rang 168 h |
|---|---:|---:|---:|---:|
| Long, 2020 (366 j) | 56,696 % | 57,523 % | 57,020 % | 58,849 % |
| Long, 2021 (364 j) | 55,838 % | 55,826 % | 55,558 % | 54,117 % |
| Récent, 2021 (364 j) | 55,838 % | 56,412 % | 55,265 % | 53,029 % |

En 2020, le rang 168 h émet 67 fois, change 26 décisions (17 corrections / 9 dégradations) et sa borne basse de gain est +0,078 point. En 2021, sur 64 émissions, il inverse ce bilan : 7/13 au fit long, 12/22 au fit récent. À support d’émissions commun, le résultat 2021 peut remonter à 56,657 % au fit récent mais la borne du gain reste négative (−0,063 pt) et le fixe sur ce support fait 56,681 %. Le contrôle dernier signe aux mêmes émissions ne bat pas TWIN. La fréquence était stable [sans labels](../20261214_d1_gap_rolling_structure/REPORT.md), la qualité des corrections ne l’est pas. Aucun résultat transféré et aucun 60 % atteint ; réserve fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 TWIN_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée.