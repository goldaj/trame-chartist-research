# D1 · Isoler l’argent de l’or ne relève pas TWIN

| BTC hausse J+1 | 2020, 366 jours | 2021, 365 jours |
| --- | ---: | ---: |
| TWIN | 56,652 % | 55,698 % |
| Résumé âge et BTC précédent | 56,823 % | 54,320 % |
| Or seul | 53,360 % | 53,785 % |
| Or et argent séparément | 52,518 % | 54,601 % |
| Argent / or | 55,744 % | 55,190 % |
| Rapport reculé d’une séance | 55,638 % | 55,430 % |
| Résidu argent hors or | 55,487 % | 54,642 % |
| Or + résidu argent | 52,518 % | 54,080 % |

Le résidu est orthogonal sur TRAIN par construction, pas nécessairement hors échantillon. Le coefficient de projection sur l’or varie avec la durée (1, 5, 20 séances) et de 2020 à 2021 : **0,395/1,174/1,252**, puis **0,606/1,500/1,646**. Le rapport coefficient fixe 1 et le résidu seul font mieux que l’addition simple en 2020, mais pas de gain répliqué et aucun ne bat TWIN. En 2021 le rapport retardé fait légèrement mieux que le rapport à date, sans dépasser TWIN. Le résidu répare 39/20 décisions, pour 45/24 dégradations ; IC95 vs TWIN [−4,559 ; +2,190] et [−4,480 ; +2,462] points.

Couverture de **253/252** séances source distinctes. [SLV est un NAV](../20261215_world_slv_nav_qualification/REPORT.md), GLD un cours de clôture. Deux jours calendaires de retard ne certifient pas un horodatage de première publication, mais empêchent d’assimiler les deux clôtures naivement. Précontrôle UTC et vérification de troncature passés. Rejouer au checkout avec `PYTHONPATH=. python check.py <squelette D1> <pilote SLV/GLD H1> <lecteur SLV NAV> <archive sponsor> <calendrier GLD>`. Pas de réserve ni données individuelles.