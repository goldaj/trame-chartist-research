# H1-442 · SPANCLAUSE : reconnaître une sortie de fourchette ne suffit pas

Le même alphabet décrit des bougies contenues, englobantes, disjointes ou chevauchantes. Puis deux règles relient trois bougies : compression suivie d’une sortie de la fourchette mère, et expansion suivie d’un retour à l’intérieur de la première. Le parseur sépare les sorties hautes et basses et reste invariant à l’échelle. Parmi les fenêtres évaluées, on observe 23 895 sorties hautes, 22 990 basses, 2 930 doubles et 1 620 retours après expansion ; ce sont des occurrences dans des fenêtres glissantes, pas des événements indépendants.

| Bras | Direction équilibrée H+1 | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Lettres et clauses | 55,577 % | 0,245596 |
| Condition de clause désynchronisée | 55,593 % | 0,245614 |
| Lettres seules | 55,554 % | 0,245616 |
| Marges seules | 55,585 % | 0,245618 |

Sur 43 800 origines, −0,138 point par rapport à CUT (IC apparié mensuel [−0,275 ; −0,007]) et −0,017 face aux clauses désynchronisées. Le Brier est nominalement meilleur mais pas la direction. Le petit avantage sur les lettres seules n’est pas établi.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/spanclause_h1.py), [agrégats](metrics.json). Deux répliques identiques ; origine, collision et changement d’échelle vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/spanclause_h1.py exotic442/a`. Entrées épinglées ; aucune sortie individuelle publiée, réserve fermée.
