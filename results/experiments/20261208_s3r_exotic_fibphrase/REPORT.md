# H1-449 · FIBPHRASE : la date des coupes adaptatives ne suffit pas

Les clauses ferment après 3, 5, 8 ou 13 heures selon le sens accumulé. Les clauses de 3 heures représentent 56,4 % des fermetures ; 34 211 des 43 056 fenêtres ajustées laissent un fragment ouvert. Le plan de coupe de la semaine précédente, appliqué aux prix actuels, a pratiquement la même distribution de longueurs. Il constitue un témoin qui garde la cadence sans garder les frontières adaptées à la courbe courante.

| Bras sur 43 800 origines | Direction équilibrée H+1 | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Extensions adaptatives | 55,610 % | 0,245556 |
| Coupe fixe toutes les cinq heures | 55,591 % | 0,245562 |
| Plan de coupe retardé d’une semaine | 55,617 % | 0,245559 |
| Marges simples | 55,619 % | 0,245566 |

La grammaire change 1 046 décisions et perd −0,104 point contre CUT (IC apparié mensuel [−0,254 ; +0,050]). Elle fait à peine moins bien que la coupe retardée (−0,007 point ; IC [−0,147 ; +0,150]). Le petit gain nominal de Brier n’est pas un gain de direction. Les occurrences des fenêtres glissantes ne sont pas des événements indépendants.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/fibphrase_h1.py), [agrégats](metrics.json). Deux répliques identiques ; collision, préfixes immuables dans une fenêtre et garde temporelle contrôlés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/fibphrase_h1.py exotic449/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
