# H+1 : ordre des alternances de base ETH/BTC

8338 heures WARM et 8413/8759 heures MONITOR couvertes ; repli CUT ailleurs. L’alternance stricte compte les résidus successifs de signe opposé et leur plus petite amplitude. Les permuter conserve l’histogramme et la plage de chaque fenêtre de 24 h. Le témoin à retard est construit sur une fenêtre précédente tout aussi complète.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 |
| distribution | 53.856 % | 33 / 29 | 0.24822 | -0.10 |
| sequence | 53.788 % | 35 / 37 | 0.24824 | -0.16 |
| shuffled | 53.830 % | 49 / 47 | 0.24823 | -0.15 |
| lag24 | 53.701 % | 61 / 70 | 0.24818 | -0.29 |

La différence entre deux clôtures sur un horaire commun ne prouve pas une avance de réception, ni un arbitrage. Score exploratoire, aucun modèle promu. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
