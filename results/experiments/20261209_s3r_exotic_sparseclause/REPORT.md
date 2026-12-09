# H1-795 SPARSECLAUSE · Faire taire des clauses ne suffit pas

**55,634 %** de précision équilibrée contre **55,663 %** pour une lecture uniforme et **55,714 %** pour CUT. Le décodeur annule réellement au moins une des quatre clauses sur **22,19 %** des heures ajustées (313 à deux clauses, 9 242 à trois). Les poids moyens par position restent très proches de 25 %. Les tests directionnels ne montrent pas de gain, même si le Brier brut est le meilleur du lot.

| Lecture | H+1 | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Ridge sur les quatre clauses | 55,707 % | 0,245557 | 376 / 383 |
| Lecture uniforme | 55,663 % | 0,245554 | 681 / 666 |
| Softmax | 55,662 % | 0,245549 | 697 / 682 |
| Projection parcimonieuse | 55,634 % | 0,245541 | 718 / 715 |

**Trois corrections nettes ne sont pas un gain équilibré.** Contrôle supplémentaire sur l'archive privée : +3,056 points sur le rappel des hausses (703 corrections, 15 dégradations), mais −3,218 points sur celui des non-hausses (15 corrections, 700 dégradations). L'IC95 % mensuel de la précision équilibrée contre CUT, −0,244 à +0,085 point, recouvre zéro. Contre la lecture uniforme : −0,104 à +0,041 point.

Représentation fixe (quatre groupes de quatre bougies, corps/mèches et position), mêmes 32 pas pour les trois lectures apprises, test du gradient de la projection hors des points où elle n'est pas différentiable. Les 43 800 origines sont conservées dont 43 056 avec correction ; embargo 20 heures. Temps réel **26,65 s / 26,60 s** sur un thread, deux résultats et archives privées identiques octet pour octet ; aucun prix ou résultat par observation publié. Réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/sparseclause_h1_795.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/sparseclause_h1_795.py exotic795/a`.
