# H1-713 INTERVALTENSE — inclusion de plages et signe de la clôture suivante

**Pas de gain.** Reconnaître qu'une bougie en contient une autre ne fait pas mieux que comparer simplement leurs largeurs. Les plages contenues et englobantes ne sont pourtant pas rares : 41 373 et 33 347 fenêtres ajustées en contiennent respectivement au moins une.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges seules | 55,687 % | 0,245603 | 315 / 329 |
| Type décalé | 55,705 % | 0,245625 | 366 / 372 |
| Largeur seule | 55,728 % | 0,245612 | 413 / 411 |
| Inclusion des plages | 55,656 % | 0,245620 | 351 / 379 |

43 800 origines, 43 056 ajustées. L'inclusion change tous les vecteurs face à la lecture par largeur, et 33 678 face au type décalé. Delta vs CUT −0,059 point, IC mensuel 95 % [−0,201 ; +0,081] ; vs largeur −0,072 [−0,181 ; +0,036]. Pour le signe de la clôture suivante, le repère est le milieu des extrêmes cumulés de la paire, dans l'échelle log. Égalité des plages = type autre. Le point légèrement supérieur du témoin de largeur n'établit pas de nouveau repère.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/intervaltense_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.intervaltense_h1 sortie`. Vérifié : égalités, causalité des paires et invariance d'échelle et au futur. Replays exacts (1,99 et 1,87 s), JSON et prédictions privées. Aucune réserve 2022–26, aucun ordre, aucun PnL.