# D1 — Un jury COT, taux réels et VIX ne stabilise pas le vote

| Route J+1 | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| Vote de trois experts | **62,675 %** | 52,073 % |
| Jury de trois signes externes | 58,785 % | 52,513 % |
| Même jury, éditions antérieures | 58,890 % | 51,190 % |

Les mécanismes testés sont le sens des positions COT, le niveau et la pente des taux réels, la structure VIX/VIX3M. Le jury ne statue que sur les 95 et 82 origines où les experts ne donnent pas tous la même réponse et les sources ont le support prévu. Il corrige 20 et 22 erreurs du vote dans les deux lots, mais en crée 31 et 20. Écart vs TWIN : **+2,133 points** en 2020 (intervalle par mois [−0,282 ; +4,827]), **−3,185 points** en 2021 ([−7,396 ; +0,063]). Le témoin retardé est meilleur en 2020 et pire en 2021. Aucun avantage reproduit.

Le complément de chaque porte booléenne sert ici d'opinion opposée, pas de neutralité; ne pas en conclure que chaque non-inversion de VIX est un signal positif. Les sources conservent la garde et la disponibilité du [parent](../20261216_valid_j1_volume_precedence_oracle_increment/REPORT.md); le masque du menu reste volontairement identique, y compris les conditions de disponibilité d'un bloc non votant. Précontrôle UTC et scores du menu gelé reproduits, aucun accès aux années réservées. `PYTHONPATH=. python check.py frozen_pressure.py . frozen_parent.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
