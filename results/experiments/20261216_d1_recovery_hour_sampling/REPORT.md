# D1 — Les coupes changent avec la phase d'échantillonnage, pas le verdict

| Échantillonnage du chemin | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| 24 clôtures horaires | 52,386 % | 51,298 % |
| Clôtures aux heures paires | 54,947 % | 54,693 % |
| Clôtures aux heures impaires | **56,797 %** | 52,367 % |

Face à la grille complète, la phase paire change les dates de fermeture sur **146 et 176 jours**, et la phase impaire sur **167 et 169**. Les tokens finaux changent dans 96 / 120 jours pour la paire et 123 / 121 pour l'impaire. Le petit avantage impaire de +0,145 point en 2020 est suivi d'un déficit de −3,330 points, et le témoin pair fait mieux en 2021 sans dépasser TWIN. Il ne faut pas sélectionner la phase d'après ces lots. Brier impaire 0,241328 puis 0,253762 (TWIN 0,243257 / 0,249911).

Ouverture et dernière clôture communes, seuil basé sur l’amplitude précédente inchangé, âge calculé sur l’heure réelle pour chaque phase. Le bras complet reproduit exactement le [parent](../20261216_d1_mutual_drawdown_boundaries/REPORT.md); aucune marche fictive injectée. Précontrôle UTC, réserve fermée. `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
