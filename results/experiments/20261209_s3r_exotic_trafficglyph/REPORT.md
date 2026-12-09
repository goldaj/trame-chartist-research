# H1-770 · TRAFFICGLYPH — les lettres se bloquent, pas de signal directionnel

Les deux voies symboliques (corps/mèches) interagissent pendant quatre pas synthétiques. Le blocage inter-voies change au moins un champ dans **91,63 %** des fenêtres par rapport au témoin à voies indépendantes et dans **88,54 %** par rapport à la mèche tournée. La règle distingue donc bien les mots ; ce ne sont pas des simulations d'heures futures.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Deux voies en interaction | 55,613 % | 0,245617 |
| Voies indépendantes | 55,634 % | 0,245617 |
| Mèche tournée | 55,618 % | 0,245618 |
| Moments seuls | 55,600 % | 0,245617 |

612 corrections, 657 dégradations ; −0,101 point sur CUT (IC 95 % par mois **[−0,268 ; +0,069]**). Aucun gain sur les témoins. 43 800 origines, 43 056 ajustées ; fixture de collision, conservation des lettres par signe et invariance au futur ; deux replays privés/agrégés identiques, 1,611 s au premier. Aucun ordre ni accès réserve.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.trafficglyph_h1_770 exotic770/a
python -m research.token_grammar.trafficglyph_h1_770 exotic770/b
cmp exotic770/{a,b}/metrics.json
cmp exotic770/{a,b}/private_predictions.npz
```
