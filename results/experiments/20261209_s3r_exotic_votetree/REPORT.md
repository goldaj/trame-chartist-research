# H1-754 · VOTETREE

La contraction par paires change **60,24 %** des origines et **20,78 %** des champs par rapport au vote à plat. Aucun champ de signe opposé sur ce lot : les différences observées traversent zéro. Cela ne prouve pas qu'un signe opposé soit impossible en général.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Désaccord arbre chronologique moins vote | 55,450 % | 0,245671 |
| Désaccord arbre à parentés permutées moins vote | 55,719 % | 0,245584 |
| Vote à plat | 55,601 % | 0,245678 |
| Arbre brut | 55,512 % | 0,245750 |
| Moments seuls | 55,600 % | 0,245617 |

Le candidat corrige 896 décisions mais en dégrade 1 013. Il perd −0,264 point contre CUT (IC apparié par mois 95 % [−0,451 ; −0,087]) et −0,270 contre la permutation ([−0,451 ; −0,089]). Le témoin permuté ne justifie pas une promotion : son +0,005 point brut contre CUT n'est pas le contraste préspécifié et il corrige autant qu'il dégrade.

43 800 origines pré-2022, couverture intégrale, 43 056 ajustées. Empreintes du code, source, référence et protocole dans `metrics.json`. Fixture de non-associativité et modification du futur vérifiées, deux replays octet pour octet ; premier calcul mural 1,051 s sur CPU. Pas de G1/G2/CX96 alignés ici, pas de réserve ni d'ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.votetree_h1_754 exotic754/a
python -m research.token_grammar.votetree_h1_754 exotic754/b
cmp exotic754/{a,b}/metrics.json
cmp exotic754/{a,b}/private_predictions.npz
```
