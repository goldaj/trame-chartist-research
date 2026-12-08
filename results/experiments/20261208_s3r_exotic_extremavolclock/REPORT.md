# H1-700 EXTREMAVOLCLOCK — extrêmes mesurés en volume écoulé

**Aucun gain de direction.** Conserver strictement les mêmes événements haut/bas mais les positionner selon la part de volume déjà échangée modifie tous les vecteurs ajustés et 474 décisions par rapport à l'horloge uniforme. Les deux scores restent presque identiques ; décaler les volumes ne fait pas moins bien.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges seules | 55,648 % | 0,245597 | 490 / 521 |
| Horloge uniforme | 55,640 % | 0,245591 | 719 / 755 |
| Volumes décalés | 55,650 % | 0,245590 | 733 / 765 |
| Horloge de volume | 55,633 % | 0,245608 | 690 / 728 |

43 800 origines, 43 056 ajustées. Delta vs CUT −0,082 point, IC mensuel 95 % [−0,240 ; +0,089]. Delta vs uniforme −0,007 [−0,083 ; +0,071] ; vs décalé −0,017 [−0,128 ; +0,094]. Chaque position est le milieu d'une minute en part de volume, pas une hypothèse sur l'ordre des transactions au sein de la minute. La variante uniforme est appariée selon cette définition d'intervalle de milieux, pas une reproduction exacte de la largeur inclusive de H1-691.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/extremavolclock_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.extremavolclock_h1 sortie`. Deux replays exacts (16,67 et 15,82 s). Tests de l'horloge uniforme et nulle, effet d'un changement d'horloge, total de volume conservé et mutation future. Pas de score de prochain symbole, de réserve 2022–26, d'ordre ou de rentabilité.