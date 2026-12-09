# H1-762 · RANKFRAY — les inversions à différentes distances ne battent pas le rang moyen

**46,44 %** des comparaisons corps–mèches sont inversées, **53,56 %** concordantes et seulement **0,0007 %** liées. Tourner la mèche change 52,10 % des comparaisons. La densité non signée est pratiquement constante et produit exactement les mêmes décisions que les champs sans classement : ce contrôle est peu informatif.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Concordance par distance | 55,621 % | 0,245637 |
| Mèche tournée | 55,661 % | 0,245647 |
| Concordance moyenne sans distance | 55,702 % | 0,245628 |
| Marges seules | 55,660 % | 0,245626 |

Différence **−0,094 point** contre CUT, IC 95 % par mois **[−0,206 ; +0,022]**. 379 corrections et 420 dégradations ; la lecture par distance ne dépasse pas non plus le rang global. La mèche tournée change le voisinage mais le socle est laissé fixe. Pas de nouveau repère.

43 800 origines, 43 056 ajustées, repli CUT ailleurs. Empreintes du code, des prix H1 et de la référence dans `metrics.json`. Fixtures et deux replays privés/agrégés identiques octet pour octet ; aucun prix ou décision par cas publié. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.rankfray_h1_762 exotic762/a
python -m research.token_grammar.rankfray_h1_762 exotic762/b
cmp exotic762/{a,b}/metrics.json
cmp exotic762/{a,b}/private_predictions.npz
```
