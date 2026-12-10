# VALID · Épreuve annuelle du rythme complémentaire

Les 43 800 origines, prévisions et seuils H1-1016 sont inchangés. Le témoin à rythme inversé donne +0,053 point sur le TRAIN long (IC95 % par mois [−0,037 ; +0,145]) mais −0,153 point sur le TRAIN court. Le score de Brier global se dégrade pour les deux. Années 2017→2021, long : +0,130 ; −0,022 ; 0,000 ; +0,129 ; +0,023 point. Court : cinq baisses.

| Coupes possibles | Heures | Δ long contre CUT, points | Δ court, points |
|---|---:|---:|---:|
| Ni l'une ni l'autre | 11 167 | +0,149 | +0,005 |
| Original seul | 11 394 | −0,052 | −0,330 |
| Complément seul | 12 739 | +0,104 | −0,188 |
| Les deux | 8 500 | −0,025 | −0,091 |

Le plus fort écart dans les strates apparaît sans aucune coupe, avec des marginales encore actives. On ne peut pas attribuer le gain global au rythme complémentaire. Cette décomposition est descriptive et a posteriori, pas une validation. La précision équilibrée par strate n'est pas additive. Deux calculs identiques, aucun ajustement ni accès à la réserve. Rejouer après H1-1016 avec `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_duo_year.py /tmp/trame-h1016/private_predictions.npz` (le chemin pointe vers la sortie locale de H1-1016).
