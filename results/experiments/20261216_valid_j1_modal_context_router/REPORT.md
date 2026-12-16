# VALID · Le contexte récent ne débloque pas les corrections du mode à J+1

| Décodeur de désaccords, appris sur 2020 | AUC appariée 2021 | Brier des 71 désaccords | Réparations / torts | Direction sur 365 jours |
|---|---:|---:|---:|---:|
| Fréquence 2020 seule | 50,00 % | 0,25859 | 0 / 0 | 55,70 % |
| Rapport de confiance seul, figé | 44,16 % | 0,26199 | 0 / 0 | 55,70 % |
| Rapport de confiance seul, actualisé | 28,57 % | 0,25880 | 0 / 0 | 55,70 % |
| Rapport + contexte récent, figés | 53,25 % | 0,26595 | 0 / 0 | 55,70 % |
| Rapport + contexte récent, actualisés | 41,56 % | 0,26440 | 0 / 1 | 55,42 % |

Les entrées ajoutées sont l’amplitude du dernier jour comparée aux sept précédents et l’accord de son signe avec TWIN. Elles aident le classement figé dans certains désaccords, mais **dégradent l’erreur probabiliste** face à la prévalence 2020 et ne donnent aucune bascule au seuil fixé. La version qui apprend après chaque réponse crée une seule erreur supplémentaire, sans rien corriger. Il ne faut pas rouvrir le seuil sur ces 71 événements pour fabriquer des changements : on a déjà constaté une faible séparation du [rapport de confiance sans contexte](../20261216_valid_j1_modal_ranking_audit/REPORT.md).

Ajustement sur les 99 désaccords de 2020 ; 2021 est chronologiquement ultérieur mais déjà exploré dans les autres tests, donc non confirmatoire. AUC par paires de même mois et même signe TWIN, pas une BA. Précontrôle UTC, support commun et mutation des étiquettes futures de réparation vérifiés. Réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
