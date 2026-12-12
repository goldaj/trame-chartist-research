# H+1 : mieux ordonner les passages ne rend pas la règle plus prédictive

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Audit de résolution](../20261212_gram_barrier_resolution_refinement/REPORT.md). **17 183 origines** appariées en 2020/21 hors semaines de découverte, **1 719 doubles franchissements**. M1 résout 1 717 et M5 1 679, sans sens contradictoire lorsque les deux sont résolus. Cibles vérifiées sur les clôtures Bitstamp. Décision de continuation définie avant lecture des résultats, aucun fit.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| CUT | **55,343 %** | **0,246266** | – |
| Ordre certifié M1 | 54,565 % | 0,247449 | 559 / 694 |
| Ordre certifié M5 | 54,565 % | 0,247464 | 550 / 685 |
| Direction de la bougie H1 | 54,596 % | 0,247398 | 639 / 769 |
| M1 retardé d’une heure | 54,418 % | 0,247811 | 412 / 572 |

L'écart de M1 à CUT est **−0,778 point**, IC apparié mensuel **[−1,175 ; −0,345]**. M1 révèle des ordres au-delà de M5, mais cette règle répare neuf erreurs de plus et en ajoute aussi neuf. Sur toute la cohorte avec repli CUT : M1 **55,410 %** vs **55,714 % CUT**. La représentation n'est pas réfutée pour d'autres usages, mais cette règle de continuation est écartée. Pas d'inversion de signe après observation ni de publication par cas. Réserve fermée.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_barrier_order_pilot/check.py results/experiments/20261212_gram_barrier_resolution_refinement/check.py`.