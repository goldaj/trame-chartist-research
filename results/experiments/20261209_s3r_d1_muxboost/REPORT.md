# D1-682 · MUXBOOST — davantage de passes n'aide pas la grammaire des quadrants

Sur les mêmes 13 champs prix/volume de D1-678, modifier seulement le décodeur : Ridge, suite d'arbres à un seuil et suite d'arbres qui croisent deux seuils. 13 choix à chaque pas, minimum 16 observations par feuille. Les deux seuils résolvent une non-linéarité XOR synthétique exacte que le seuil simple ne peut pas résoudre ; cela ne devient pas un avantage BTC.

| Décodeur | BA à 8 pas | BA à 32 pas | Feuilles max à 8 / 32 pas |
|---|---:|---:|---:|
| Un seuil | 53,124 % | 52,523 % | 16 / 64 |
| Deux seuils | 53,488 % | 52,421 % | 32 / 128 |
| Ridge | 53,512 % | — | — |
| TWIN | 54,521 % | — | — |

Brier du candidat principal à 8 pas (deux seuils) 0,248323, TWIN 0,247736, Ridge 0,248045. Il corrige 98 décisions, en dégrade 108, et perd **1,032 point** contre TWIN (IC 95 % par mois **[−2,694 ; +0,697]**). 32 pas font numériquement moins bien dans les deux familles ; le contraste 8 vs 32 à profondeur double reste incertain, [−0,281 ; +2,504] points. La capacité ajoutée se compte en feuilles possibles ; les seuils simples et doubles ont le même nombre de candidats mais pas le même nombre de coefficients actifs.

1 826 origines, 1 706 ajustées. Premier lot entier (quatre bras, référence et métriques) 1,16 s mural, 0,91 s utilisateur CPU, un thread, 0,17 s système. Fixture et deux sorties identiques octet pour octet. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.muxboost_d1_682 daily682/a
python -m research.token_grammar.muxboost_d1_682 daily682/b
cmp daily682/{a,b}/metrics.json
cmp daily682/{a,b}/private_predictions.npz
```
