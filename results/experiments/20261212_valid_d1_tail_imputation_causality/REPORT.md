# VALID : les trois imputations ignorent bien le futur sur toutes les dates
1 826 origines identiques au J+1. Nombre de lignes où au moins un champ change d'au-delà de 1e−12 :

| Mutation | TWIN complet | Continuation | Miroir | Médiane |
|---|---:|---:|---:|---:|
| Amplifier prix/volumes des trois heures masquées | 1 826 | 0 | 0 | 0 |
| Contracter ces mêmes heures | 1 826 | 0 | 0 | 0 |
| Changer la clôture du jour cible | 0 | 0 | 0 | 0 |
| Changer la clôture de la veille (passé) | 1 826 | 1 826 | 1 826 | 1 826 |

Le test montre que la [comparaison négative](../20261212_d1_tail_causal_imputation/REPORT.md) ne vient pas d'une lecture accidentelle de la fin de journée. La construction des trois bras contient bien de l'information du passé (témoin positif) ; leur utilité prédictive reste non établie. Ces tests vérifient les mutations prévues, pas toutes les voies de fuite possibles dans une chaîne de données en production.

Aucun modèle ni label lu, aucun prix ou millésime de réserve. Rejeu depuis le bac `OPENBLAS_NUM_THREADS=1 python /chemin/check.py`, [module testé](../20261212_d1_tail_causal_imputation/check.py) renommé `imp_input.py` et ses helpers.
