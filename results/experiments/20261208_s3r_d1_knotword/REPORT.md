# D1-367 · KNOTWORD : deux coupes adaptatives sans gain établi

La grammaire coupe d’abord au plus grand écart à la droite entre les extrémités, puis répète cette règle dans l’un des deux morceaux. Le deuxième nœud tombe à gauche dans 886 des 1 706 jours ajustables. Les deux positions coïncident avec celles de la semaine précédente seulement neuf fois : le mécanisme fait bien varier la coupe.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Deux nœuds adaptatifs | 53,470 % | 0,248052 |
| Un seul nœud adaptatif | 52,877 % | 0,247984 |
| Deux nœuds fixes | 52,461 % | 0,248035 |
| Nœuds de la semaine précédente | 52,715 % | 0,248022 |
| Marges simples | 52,393 % | 0,247860 |

La variante adaptative change 280 décisions. Elle perd −1,050 point contre TWIN (IC apparié mensuel [−2,887 ; +1,060]). Elle dépasse la coupe fixe de +1,009 point brut (IC [−0,468 ; +2,675]), donc pas d’effet établi de la hiérarchie. Toutes les phrases sont calculées après fermeture complète de leur fenêtre : elles ne prétendent pas annoncer le deuxième nœud en temps réel.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/knotword_d1.py), [agrégats](metrics.json). Deux répliques identiques ; collision, égalités, échelle et garde testées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/knotword_d1.py daily367/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
