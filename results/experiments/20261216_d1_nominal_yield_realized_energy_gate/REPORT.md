# J+1 — L’amplitude réalisée du taux 10 ans n’aide pas le choix de la pression

| Direction équilibrée BTC | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Amplitude récente > amplitude passée | 57,896 % | 53,142 % |
| Même règle cinq séances plus tôt | 60,095 % | 53,437 % |
| Amplitude après retrait du mouvement moyen | 57,014 % | 53,718 % |

Le filtre nominal ne bat pas le délai et n’améliore pas TWIN en 2021 (−2,555 points [−4,837 ; −0,394], Brier dégradé). Ouvre la règle sur 149 puis 153 origines, mais ne répare que 18 puis 7 erreurs, contre 16 puis 16 nouvelles erreurs. Le 60,095 % de 2020 appartient au témoin retardé sur le lot déjà connu ; il ne se reproduit pas en 2021. Contrôle négatif figé, aucun candidat promu.

La mesure est la moyenne des carrés de variations observées du taux nominal. Elle n’est pas une volatilité implicite comme [TYVIX ou MOVE](../20261216_world_tyvix_move_historical_boundary/REPORT.md). Sources Treasury nominales épinglées et horloge comme dans [le pilote de pente](../20261216_d1_treasury_bear_steepening_gate/REPORT.md), précontrôle UTC réussi. Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`. Aucune réserve ni score de rentabilité.
