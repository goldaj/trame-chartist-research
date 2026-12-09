# H1-767 · RANKBOOST — décoder à plusieurs seuils, sans gain de direction établi

Même grammaire de rangs corps/mèches, même support et mêmes cibles que H1-762. Le candidat principal croise deux seuils et s'arrête à 8 pas. Le mécanisme de feuilles peut apprendre XOR sur la fixture, sans lire les labels hors TRAIN.

| Décodeur | BA 8 pas | BA 32 pas | Brier 8 / 32 pas |
|---|---:|---:|---:|
| Un seuil | 55,697 % | 55,752 % | 0,245451 / 0,245456 |
| Deux seuils | 55,572 % | 55,640 % | 0,245460 / 0,245557 |
| Ridge | 55,621 % | — | 0,245637 |
| CUT | 55,714 % | — | 0,245642 |

Le candidat principal corrige 907 décisions et en dégrade 968. Écart à CUT **−0,143 point**, IC 95 % par mois **[−0,323 ; +0,046]**. Brier en baisse de moins de 0,0002 ; on ne revendique pas de gain de direction. Le témoin à un seuil et 32 pas franchit CUT de **0,038 point brut**, mais n'est pas le contraste primaire. Plus de pas change davantage de décisions ; les paires ne font pas mieux que les stumps de durée égale.

Matrice totale 1,56 s murales, 1,17 s utilisateur CPU, 0,38 s système, un thread. Maximum de 16/64 feuilles pour un seuil et 32/128 pour deux. 43 800 origines, 43 056 ajustées. Fixtures d'invariance de causalité et deux replays privés/agrégés identiques. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.rankboost_h1_767 exotic767/a
python -m research.token_grammar.rankboost_h1_767 exotic767/b
cmp exotic767/{a,b}/metrics.json
cmp exotic767/{a,b}/private_predictions.npz
```
