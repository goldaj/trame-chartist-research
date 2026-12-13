# J+1 · Les séries d’erreurs passées ne réparent pas TWIN

[Protocole](PROTOCOL.md) gelé avant exécution. TRAIN 712 origines admissibles, test exploratoire 1 096 mêmes journées UTC 2019–2021. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python /chemin/vers/run.py` depuis une copie configurée avec l'archive TWIN épinglée. Les deux contrôles passent : même taux d'erreurs mais longueur terminale différente ; perturbation des issues non encore admises sans effet sur la série passée.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées |
|---|---:|---:|
| TWIN | 55,103 % | — |
| Fraction sans ordre | 54,724 % | 19 / 23 |
| Longueur terminale | 54,157 % | 59 / 68 |
| Longueur retardée de sept jours | 54,749 % | 36 / 40 |

Longueur terminale vs TWIN : −0,946 point, IC 95 % apparié mensuel [−2,868 ; +1,043] points. Elle répare 34 hausses et introduit 29 erreurs sur cette classe, mais répare 25 non-hausses et en dégrade 39. Ainsi elle change des décisions, sans gain des deux classes ni preuve que l'ordre aide. Le bras retardé et le témoin sans ordre sont tous deux devant, sans battre TWIN. Ne pas réoptimiser la fenêtre sur les mêmes jours ; ce résultat ne borne pas les signaux réellement nouveaux. Réserve fermée.
