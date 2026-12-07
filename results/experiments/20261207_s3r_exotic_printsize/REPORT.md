# H1-443 · PRINTSIZE : volume moyen par transaction, pas de signal supplémentaire

Sur 37 124 origines où le temps présent et le témoin d'une semaine ont des bougies Binance exactes et valides (36 268 ajustées), le proxy volume moyen par transaction et le volume par heure ont une corrélation de 0,677. On teste si le premier change la lecture d’un déséquilibre d’agression qui contredit le corps de la bougie. Ce proxy n'identifie aucun opérateur ni aucune transaction individuelle.

| Bras sur 43 800 origines, CUT hors couverture | Direction équilibrée H+1 | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Taille moyenne réelle | 55,630 % | 0,245629 |
| Volume simple dans les mêmes termes | 55,639 % | 0,245631 |
| Taille moyenne retardée d’une semaine | 55,609 % | 0,245631 |
| Marges seules | 55,625 % | 0,245630 |

Le bras taille change 334 décisions, sans gain : −0,085 point contre CUT (IC apparié par mois [−0,158 ; −0,010]) ; −0,010 point contre le volume simple (IC [−0,032 ; +0,013]). Le Brier nominalement meilleur n’est pas une preuve d’amélioration directionnelle ni d’un effet inter-places. Le témoin en retard décale la taille, mais pas le déséquilibre et les contradictions avec lesquels on l’interagit.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/printsize_h1.py), [agrégats](metrics.json). Deux répliques identiques, collision, invariance d’échelle, garde et trou vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/printsize_h1.py exotic443/a`. Les archives et le repère sont épinglés par empreinte. Pas de sortie individuelle ni d’ouverture de la réserve.
