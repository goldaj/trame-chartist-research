# H+1 · Déplacer la fenêtre avec l’heure de New York ne change aucune décision

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 10 430 désaccords TRAIN ; 8 760 heures par année MONITOR. Les deux repères civils (15/16 h New York ou 20/21 h UTC fixe) activent chacun 524 puis 522 origines mais diffèrent **340 fois par an**, dont 150/109 désaccords CENSOR.

| Contexte | BA 2020 | BA 2021 |
|---|---:|---:|
| Contexte de base | 56,830 % | 53,807 % |
| + Fenêtre civile New York | 56,830 % | 53,807 % |
| + UTC fixe | 56,830 % | 53,807 % |
| + Témoin midi NY | 56,883 % | 53,747 % |

Malgré ce vrai déplacement de masque, ni la fenêtre NY ni UTC ne donne une bascule corrigée ou dégradée au seuil gelé. Le témoin midi change 13 puis 17 décisions : 9/4 et 6/11 réparations/dommages, bornes basses −0,005 et −0,127 point. Même le gain nominal ne transfère pas. Les fenêtres sont de simples repères civils, pas des événements de marché vérifiés. Ne pas ajuster l’heure à ces résultats. Oracles 74,037 % et 70,655 % rétrospectifs, pas des prévisions. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py CUT_NPZ CENSOR_NPZ`. Pas de prix ni cas individuels, réserve fermée.
