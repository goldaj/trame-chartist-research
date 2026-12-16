# VALID — Le ratio VIX/VIX3M ne sait pas classer les corrections de TWIN

En prenant les jours où la pression et TWIN donnent des réponses opposées, l’AUC donne la probabilité de mieux classer une réparation qu’une dégradation (50 % = hasard, égalités à demi-crédit).

| Score de classement | 2020, 50 réparations / 42 dégâts | 2021, 17 / 32 |
|---|---:|---:|
| Ratio VIX/VIX3M | **50,0 %** [30,3 ; 68,7] | **45,6 %** [35,7 ; 52,8] |
| Ratio à cinq séances de retard | 47,9 % | 48,9 % |
| VIX30 seul | 56,5 % [38,1 ; 70,2] | 56,1 % [39,2 ; 70,9] |
| Âge de la dernière observation | 55,4 % [46,9 ; 64,5] | 56,2 % [41,8 ; 76,1] |

Le continu ne sauve pas le [filtre binaire](../20261216_d1_vix_curve_pressure_gate/REPORT.md). Le niveau VIX est un peu mieux orienté descriptivement, mais l'âge seul fait presque pareil et tous les intervalles traversent 50 %. L’âge attribue beaucoup d'égalités (1 048/2 100 puis 295/544 paires) ; les paires ne sont pas indépendantes et ne remplacent pas le nombre de jours. Ne pas chercher un seuil VIX sur ces mêmes lots.

Horloge et empreintes des mêmes deux sources contrôlées comme dans le filtre J+1. Précontrôle D1 UTC réussi. Rejeu `PYTHONPATH=. python check.py pression.py dossier_vix parent.py loader.py`. Aucun modèle ajusté, aucune réserve.
