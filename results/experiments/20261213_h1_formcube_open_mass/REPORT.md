# H+1 · Compter les suites possibles n’améliore pas CUT

[Protocole](PROTOCOL.md) gelé avant exécution. La collision structurelle de l’audit (0 versus 2 continuations possibles à comptes et bords égaux), l’invariance au futur et le rejet d’un trou passent. 25 371 TRAIN ; 43 800 origines appariées, dont **7 937** avec préfixe viable (18,1 %). Le nombre exact diffère de l’espérance sans ordre interne dans **22 880** fenêtres (52,2 %). Aucune continuation réelle n’est lue.

| Modèle | Précision équilibrée | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|
| CUT | 55,714 % | — |
| Composition et bords | 55,482 % | 622 / 689 |
| Plus masse combinatoire moyenne sans ordre | 55,563 % | 580 / 615 |
| Plus masse exacte du préfixe | 55,520 % | 607 / 659 |

La masse exacte cède 0,195 point à CUT, IC 95 % apparié mensuel [−0,332 ; −0,058]. Face à la même dimension sans ordre, elle répare 86 décisions, en dégrade 103, et cède 0,043 point, IC [−0,100 ; +0,012]. Ici l'état ouvert est détectable et différent de la composition, mais l'ordre interne du préfixe n'améliore ni témoin ni repère. Ce constat est exploratoire et ne concerne pas d'autres automates ou de véritables probabilités de complétion apprises. Ne pas retoucher les âges ou les seuils sur ce lot. Réserve fermée.

Rejouer depuis une copie configurée avec les sources et archives épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python /chemin/vers/run.py`.
