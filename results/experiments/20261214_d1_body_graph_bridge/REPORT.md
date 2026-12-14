# J+1 · Relier deux corps de bougie ne permet pas de choisir le bon sens

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 128/366 et 137/364 jours émettent, dont 111/120 avant le dernier bloc. Les deux intersections sont mesurées à partir des intervalles ouverts/clôturés, pas des trajectoires réellement parcourues. L’asymétrie d’intersection s’oppose au sens de la bougie qui relie 66/80 fois.

| TRAIN 2017–19, BA | 2020 | 2021 |
|---|---:|---:|
| TWIN local | 56,696 % | 55,838 % |
| Asymétrie des deux recouvrements | 54,307 % | 53,066 % |
| Ordre des deux anciens corps | 54,983 % | **56,328 %** |
| Sens du dernier corps | 54,806 % | 55,253 % |
| Part relative du vide | 56,046 % | 54,751 % |
| Âge | **56,990 %** | 54,153 % |

Asymétrie : 16 réparations/25 dommages puis 12/22. Le témoin ordre des corps en 2021 ne gagne que sur deux différences nettes (11/9, borne basse −1,723 point) et redescend à 51,954 % sous TRAIN récent. Ni les repères ni la cible 60 % ne changent. Horloge UTC et préfixes vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, cas individuel ni réserve.
