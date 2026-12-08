# H1-452 · SYNCWORD : conserver l’incertitude d’état ne change pas le résultat

Au lieu de supposer que la pression commence à zéro, les sept états initiaux possibles lisent le même mot. Ils fusionnent avant la fin dans 28 861 des 43 056 fenêtres ajustées (67,0 %), contre 30 292 (70,4 %) après permutation. L’ordre modifie donc bien la fréquence à laquelle l’état initial devient indifférent, mais ce diagnostic n’améliore pas la prévision.

| Bras sur 43 800 origines | Direction équilibrée H+1 | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Ensemble d’états possibles | 55,630 % | 0,245574 |
| Automate démarrant à zéro | 55,608 % | 0,245576 |
| Mot permuté | 55,613 % | 0,245586 |
| Marges simples | 55,599 % | 0,245578 |

Le bras principal change 1 065 décisions et perd −0,084 point contre CUT (IC apparié mensuel [−0,237 ; +0,068]). Son +0,022 point contre l’état initial arbitrairement nul n’est pas établi (IC [−0,025 ; +0,071]). L’information d’incertitude n’est donc pas un gain exploitable pour la direction sur ce lot.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/syncword_h1.py), [agrégats](metrics.json). Deux répliques identiques ; collision, propagation exacte des sept états initiaux et garde vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/syncword_h1.py exotic452/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
