# H1-448 · TYPEPILE : les types modifient la composition, pas le pronostic

Une lettre horaire ne peut fermer la dernière lettre ouverte que si son signe est opposé et si l’activité de volume est de même type. La pile typée garde 5,40 lettres ouvertes sur douze, contre 2,32 sans type, 6,76 en fermant d’abord la lettre la plus ancienne et 6,22 quand on permute les types. La règle change donc la représentation, pas le verdict sur la direction.

| Bras sur 43 800 origines | Direction équilibrée H+1 |
|---|---:|
| CUT | 55,714 % |
| Pile typée | 55,640 % |
| Pile sans type | 55,617 % |
| Types permutés | 55,622 % |
| File typée | 55,606 % |
| Marges seules | 55,587 % |

La pile typée modifie 958 décisions. Elle perd −0,074 point face à CUT (IC apparié mensuel [−0,223 ; +0,072]) et ne se distingue pas de façon établie des types permutés, de la pile non typée ou de la file. Le gain nominal sur les marges seules (+0,053 point) ne passe pas la borne corrigée et n’est pas utile par rapport à CUT. Brier 0,245581 contre 0,245642 à titre descriptif.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/typepile_h1.py), [agrégats](metrics.json). Deux répliques identiques ; collision pile/file, conservation des lettres et garde temporelle contrôlées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/typepile_h1.py exotic448/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
