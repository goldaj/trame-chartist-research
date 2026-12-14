# J+1 · Un changement volume/étendue ne donne pas de gain répliqué

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 97/366 et 134/364 jours émettent, dont 84 et 126 avant le dernier bloc. Le sens de la lettre s’oppose au dernier rendement 45/64 fois. À ce front, puisque volume et étendue changent de signes opposés, le champ `(v-h)/(|v|+|h|)` vaut exactement le signe du changement de volume : la frontière est à deux variables, mais le bit n’est pas une nouvelle mesure d’amplitude.

| TRAIN 2017–19, BA | 2020 | 2021 |
|---|---:|---:|
| TWIN local | 56,696 % | 55,838 % |
| Sens du changement | 54,983 % | 55,313 % |
| Dernier signe de rendement | 56,310 % | **56,364 %** |
| Amplitude du volume | 55,486 % | 54,470 % |
| Amplitude de l’étendue | 56,371 % | 55,838 % |
| Âge | **57,373 %** | 54,739 % |

TRAIN proche : le sens de changement atteint 56,645 % contre 55,838 % (19 réparations/16 dommages ; borne −1,397 point), sans battre le témoin âge. TRAIN long n’atteint pas TWIN avec cette lettre. Aucune promotion ni retouche sur ces mêmes années : le marqueur décrit un front mais ne prouve pas une absorption du carnet. UTC et préfixes vérifiés ; `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, cas individuel ni réserve.
