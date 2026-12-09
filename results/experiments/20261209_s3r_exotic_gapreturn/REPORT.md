# H1-826 · GAPRETURN — sauter la même marche dans les deux sens sans y clôturer

Le prix est lu sur une échelle en points de base autour de l’ancre. Un échelon strictement enjambé est mémorisé ; y clôturer l’invalide. La clause se ferme au premier saut inverse passant par-dessus le même échelon sans qu’aucune clôture l’ait atteint. Cela ne veut pas dire qu’aucune transaction n’y a eu lieu entre deux clôtures.

| Même MONITOR, 43 800 origines, TRAIN long | Heures avec coupe | Fermeture médiane | Direction H+1 équilibrée |
|---|---:|---:|---:|
| CUT | — | — | 55,714 % |
| Aller-retour strict, 1 min | 73,90 % | 5 min | 55,676 % |
| Première enjambée sans retour | 88,93 % | 2 min | 55,701 % |
| Autoriser un passage touché | 87,95 % | 6 min | 55,730 % |
| Aller-retour strict, 5 min | 68,93 % | 15 min | 55,699 % |

La règle ajoute une frontière différente, mais le bras principal reste **−0,038 point** sous CUT (IC [−0,113 ; +0,043]). Avec 29 461 fermetures TRAIN au lieu de 14 453, il perd nominalement **0,044 point** (IC long−court [−0,093 ; +0,003]). Le témoin qui autorise de toucher l’échelon est nominalement au-dessus de CUT, sans preuve suffisante. À procédure identique, la minute détecte plus de cas et les détecte plus tôt, pas une meilleure direction. Les clauses ouvertes restent exactement sur CUT dans le bras principal.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/gapreturn_h1_826.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/gapreturn_h1_826.py exotic826/a`. Or prévu sur support apparié après cotation, réserve fermée, aucun ordre.
