# H1-446 · DIRHINGE : changer la perte ne sauve pas les clauses de fourchettes

D’après l’audit [H1-444](../20261207_s3r_exotic_marginledger/REPORT.md), la confiance seule pouvait expliquer un meilleur Brier sans meilleure décision. Ici, on conserve la grammaire H1-442 et ajuste les corrections directement sur une perte de marge signée, équilibrée entre hausse et non-hausse. Le Ridge original a été reproduit exactement avant comparaison.

| Bras sur 43 800 origines | Direction équilibrée H+1 | Réparées / dégradées face à CUT |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Marge signée équilibrée | 55,519 % | 536 / 624 |
| Marge signée, poids uniformes | 55,517 % | 537 / 626 |
| Marge signée, clauses désynchronisées | 55,519 % | 537 / 625 |
| Ridge original | 55,577 % | 411 / 471 |

La perte de marge change 1 160 décisions mais dégrade la précision équilibrée de −0,195 point contre CUT (IC apparié mensuel [−0,343 ; −0,049]). Elle ne distingue pas la grammaire réelle de la désynchronisation. Le Brier calculé à titre descriptif est de 0,245770 pour la marge équilibrée (non calibrée) contre 0,245642 pour CUT. Ce n’est pas un échec de toutes les pertes directionnelles : c’est un échec du correctif avec ces entrées et paramètres préfixés, qu’on ne devrait pas réoptimiser sur les mêmes plis.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/dirhinge_h1.py), [agrégats](metrics.json). Deux répliques identiques ; garde et modification des labels de test sans effet vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dirhinge_h1.py exotic446/a`. Entrées épinglées ; aucune sortie individuelle publiée, réserve fermée.
