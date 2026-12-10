# H1-942 · RETURNDUST : dater l’énergie de trois excursions
Quand une marche entière construite à partir de la taille et du signe des corps revient trois fois à zéro, le mot retient les trois amplitudes sans ordre et la position temporelle de l’énergie. Deux chemins artificiels ont les mêmes amplitudes, une variation quadratique totale de 22, et des centroïdes 125/22 et 113/22 ; les mots fermés avant la queue conservent la distinction. Il s’agit d’excursions de la marche quantifiée, pas d’un retour exact du prix au point de départ.

Sur **43 800 origines**, 4 450 fenêtres ferment (10,16 %, médiane 10 h). Le candidat change 72 décisions : 38 corrections et 34 dégradations.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| RETURNDUST, TRAIN long | 55,724 % |
| RETURNDUST, TRAIN court | 55,715 % |
| Même mot sans datation de l'énergie (long) | 55,726 % |
| Énergie datée après permutation (long) | 55,724 % |
| Troisième retour sans différence d’amplitudes (long) | 55,705 % |

**+0,010 point** contre CUT, IC 95 % apparié mensuel **[−0,034 ; +0,053]**. Brier 0,245649 contre 0,245642 ; enlever le centroïde ne fait pas moins bien. Les témoins réfutent l’intérêt de promouvoir la datation sur ce lot. Ce test n’est ni le calcul d’un vrai barcode sur les prix ni une validation indépendante.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/returndust_h1_942.py) · [Agrégats](metrics.json). Deux relectures CPU identiques. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/returndust_h1_942.py out/returndust`. Réserve 2022–26 fermée.
