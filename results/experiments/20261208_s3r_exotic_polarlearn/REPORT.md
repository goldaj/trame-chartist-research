# H1-454 · POLARLEARN : une règle haussière ne se transporte pas telle quelle à la baisse

Deux courbes inversées donnent exactement la même phrase une fois orientées dans le sens de leur première moitié. Mais ce rapprochement géométrique ne garantit pas la même relation avec la direction qui suit. On entraîne le modèle sur un sens, puis on l’évalue sur l’autre, à nombre d’exemples égal au témoin entraîné dans le même sens.

| Bras sur 43 800 origines | Direction équilibrée H+1 | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Transfert hausse ↔ baisse | 55,533 % | 0,245644 |
| Entraînement même sens | 55,757 % | 0,245606 |
| Mutualisation des sens | 55,650 % | 0,245604 |
| Transfert avec ordre permuté | 55,593 % | 0,245603 |

Le transfert change 1 123 décisions et perd −0,181 point face à CUT (IC apparié mensuel [−0,340 ; −0,015]), −0,224 point face à l’entraînement dans le même sens (IC [−0,391 ; −0,039]). Ce dernier est à +0,043 point nominal sur CUT, pas une amélioration établie. Le transfert fait moins bien que CUT dans les deux orientations ; l’orientation portée par la grammaire n’est pas une simple convention de signe sur ce lot.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/polarlearn_h1.py), [agrégats](metrics.json). Deux répliques identiques ; orientation, disjonction train/test et garde vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/polarlearn_h1.py exotic454/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
