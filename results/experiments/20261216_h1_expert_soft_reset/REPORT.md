# H+1 · Réapprendre les poids ne change aucune direction

| Précision directionnelle équilibrée (8 760 heures par année) | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,830 % | 53,807 % |
| Mélange statique 60 / 20 / 20 | 56,831 % | 53,736 % |
| Mélange réappris après chaque réponse | 56,831 % | 53,736 % |
| Sélection dure selon les mêmes poids | 56,830 % | 53,807 % |
| Mélange réappris avec 168 h de retard | 56,831 % | 53,747 % |

Le mix causal et le mix fixe donnent **exactement les mêmes directions** sur les deux lots. La sélection dure ne change aucune direction de CUT. Face à CUT, le mélange instantané fait 20 réparations / 19 torts et 16 / 22 ; les intervalles mensuels des différences incluent zéro. Réapprendre les poids n’améliore la Brier que d’environ 0,00000035 et 0,00000015 face au mélange fixe ; le résultat 2021 reste inférieur à CUT aussi sur cette métrique.

Les poids moyens reviennent presque exactement à l’ancre 60 / 20 / 20. Ce n’est pas une réfutation des mélanges : les deux variantes de barrières sont très proches et ne fournissent pas trois sources distinctes. Dans ce menu, optimiser ensuite la vitesse du retour à l’ancre sur les mêmes années serait peu informatif. La mutation de réponses futures laisse les émissions antérieures inchangées ; les flux parents ont leurs propres tests de causalité. Aucun accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Parent](../20261216_h1_excursion_barrier_order/check.py) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py barrier_parent.py frozen_loader.py` depuis les entrées qualifiées.
