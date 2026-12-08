# H1-453 · LOOPNEST : compter les boucles closes ne suffit pas

Cette grammaire emprunte l’idée du [comptage par quatre points](https://www.sciencedirect.com/science/article/pii/S0142112307001119). Quand un retournement est confirmé, elle peut fermer une petite excursion emboîtée entre deux plus grandes. Elle ne comptabilise pas le dernier fragment comme s’il était déjà clos. Elle détecte en moyenne 2,33 boucles, contre 1,98 avec le témoin local sans retrait et 2,18 avec permutation des premiers mouvements. Ces occurrences se recouvrent d’une fenêtre à l’autre.

| Bras sur 43 800 origines | Direction équilibrée H+1 |
|---|---:|
| CUT | 55,714 % |
| Boucles emboîtées | 55,593 % |
| Détecteur local | 55,581 % |
| Ordre permuté | 55,562 % |
| Marges simples | 55,579 % |

Le bras principal change 899 décisions et perd −0,122 point contre CUT (IC apparié mensuel [−0,260 ; +0,017]). Son petit avantage sur les témoins est compatible avec zéro. Le Brier est de 0,245567 contre 0,245642 à titre descriptif, pratiquement identique aux marges seules et moins bon que celui du témoin permuté.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/loopnest_h1.py), [agrégats](metrics.json). Deux répliques identiques ; confirmation, collision, invariance d’échelle et garde testées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/loopnest_h1.py exotic453/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
