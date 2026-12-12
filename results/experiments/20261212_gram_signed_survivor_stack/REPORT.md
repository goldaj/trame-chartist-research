# Couper quand une bougie efface deux témoins de même sens

[Protocole](PROTOCOL.md) · [Code](check.py). Deux piles tiennent les amplitudes qui n'ont pas encore été dépassées par une bougie de même sens. Un retrait simultané de deux survivants marque la frontière. Le témoin mémoire de deux comme la pile commune n'ajoutent aucune donnée au candidat.

| Janvier UTC | H1 admissibles | Deux piles | Une pile | Mémoire de deux |
|---|---:|---:|---:|---:|
| 2020 | 744 | 92 (méd. 8 h) | 129 (5 h) | 164 (4 h) |
| 2021 | 744 | 109 (méd. 7 h) | 140 (5 h) | 168 (4 h) |

Sur les 201 frontières signées, **141 (70,15 %)** coïncident avec la pile commune et **136 (67,66 %)** avec la mémoire de deux. Une simple permutation qui garde le même contenu peut supprimer une frontière signée, pas la frontière du témoin à deux corps dans la fixture. La durée est déjà différente : un futur test d'attribution devra comparer à une horloge au même taux d'émission et mêmes durées, plutôt que déclarer ces résultats prédictifs. Aucun label, score ou compte touché. Bougies Bitstamp H1 épinglées par `triscope.SOURCE`, frontières évaluées par close UTC.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_gram_signed_survivor_stack/check.py`.