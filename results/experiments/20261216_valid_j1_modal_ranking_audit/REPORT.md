# VALID · Le rapport de confiance ne classe pas les corrections J+1 de façon stable

| Probabilité qu’une correction soit mieux classée qu’un tort (AUC) | 2020 | 2021 |
|---|---:|---:|
| Rapport des probabilités du meilleur token de chaque signe, toutes paires | 52,4 % | 50,4 % |
| Même rapport, paires de même mois et signe TWIN | 50,8 % | 44,2 % |
| Marge TWIN faible, toutes paires | 48,3 % | 38,6 % |
| Marge TWIN faible, paires de même mois et signe TWIN | 43,2 % | 35,1 % |

Sur les désaccords, le rapport ne débloque pas de séparation reproductible. Les comparaisons appariées portent sur **118 et 77 paires**, issues de 99 et 71 désaccords, pas sur autant d’événements indépendants. **48,58 % et 76,70 %** des témoins après mélange des étiquettes dans les strates font au moins aussi bien que le rapport. La marge de TWIN seule classe encore moins bien ; on ne la renverse pas à partir de ces résultats descriptifs.

C’est un diagnostic de classement au sein des désaccords, pas de précision directionnelle sur l’ensemble des jours. Même support et mêmes 38/34 corrections possibles que [l'essai parent](../20261216_valid_j1_modal_relative_confidence/REPORT.md). Aucun seuil ajusté, test de mutation du futur et précontrôle UTC passés, réserve intacte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
