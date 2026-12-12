# J+1 : le chœur des boucles ne bat pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Parseur horaire figé](../20261212_h1_loop_erased_orientation/check.py). 723 jours TRAIN et **1 095 jours MONITOR** 2019–2021. Une boucle non nulle intervient au moins une fois dans 708 jours. Vote négatif dans 368 jours, neutre dans 484 et positif dans 243.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,062 % | 0,247472 | – |
| Correction constante | 55,062 % | 0,246955 | 0 / 0 |
| Occurrence sans orientation | 54,622 % | 0,246319 | 18 / 23 |
| Vote d’orientation | 54,115 % | 0,246595 | 39 / 56 |
| Vote d’orientation retardé d’un jour | 49,867 % | 0,251678 | 98 / 143 |

Écart de l’orientation contre TWIN −0,947 point (IC mensuel [−2,875 ; +1,009]). La légère amélioration du Brier n’est pas propre à l’orientation. Le bras retardé n’est pas un argument pour activer le candidat : le témoin d’occurrence est meilleur sur les deux métriques. Cible BTC Bitstamp recalculée avec clôtures UTC, perturbation des labels MONITOR sans effet sur l'ajustement. Aucun accès à la réserve ni ordre.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_loop_orientation_chorus/check.py results/experiments/20261212_h1_loop_erased_orientation/check.py`. Le code horaire imprime ses agrégats puis le script donne ceux de J+1 ; aucun prix ou choix par origine publié.
