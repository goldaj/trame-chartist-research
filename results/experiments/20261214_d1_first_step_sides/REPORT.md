# J+1 · Deux côtés du premier pas : l’asymétrie ne bat pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 86/366 et 74/364 jours émettent, dont 80 et 66 avant le dernier bloc. Le signe du déséquilibre d’excursion et celui du terminal s’opposent 49/46 fois. La grammaire produit donc une forme observable qui ne résume pas seulement la dernière position.

| TRAIN 2017–19, BA | 2020 | 2021 |
|---|---:|---:|
| TWIN local | 56,696 % | **55,838 %** |
| Asymétrie d’excursion | 55,988 % | 54,177 % |
| Côté terminal | 56,460 % | 55,032 % |
| Signe initial | 56,696 % | 55,570 % |
| Déplacement terminal | **57,314 %** | 54,470 % |
| Âge | **57,314 %** | 54,226 % |

L’asymétrie fait 2 réparations/5 dommages puis 3/9, borne basse −2,033/−2,690 points. Les témoins terminal et durée font +0,619 point en 2020 mais bornes basses négatives et ne transfèrent pas. Avec TRAIN 2020 seul, aucun bras ne bat TWIN en 2021 non plus. Ne pas réoptimiser la largeur de bande sur ces années. Précontrôle UTC, miroir, retour à l’origine et stabilité du préfixe vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, cas individuel ni réserve.
