# J+1 · Dévier des deux côtés d’une corde change le mot, sans gain de direction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 249/366 et 266/364 origines produisent un premier préfixe avec déviation des deux côtés. L’asymétrie de la forme s’oppose au déplacement net 135 et 137 fois. Front précoce pour 228 et 237 des émissions.

| TRAIN 2017–19, BA | 2020 | 2021 |
|---|---:|---:|
| TWIN local | **56,696 %** | **55,838 %** |
| Asymétrie à la corde | 55,780 % | 54,153 % |
| Net du mot | 54,867 % | 53,652 % |
| Dernier signe | 54,925 % | 52,528 % |
| Ordre des extrêmes | 52,328 % | 51,661 % |
| Durée du mot | 54,481 % | 52,809 % |

Asymétrie : 21 réparations/23 dommages puis 26/32 ; bornes basses −4,419 et −4,996 points. Le score de Brier 2021 s’améliore légèrement (0,248993 vs 0,249992), pas la direction choisie ; ce n’est pas à lui seul un gain de calibration validé. TRAIN récent n’inverse pas le verdict. Le témoin UTC et les fixtures de causalité ont passé. Rejeu `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, prévision par cas ni réserve.
