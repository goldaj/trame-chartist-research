# J+1 : le CFNAI porté entre parutions ne bat pas TWIN

Les 366 jours de 2020 et 364 de 2021 sont couverts (13 épisodes par année test avec le millésime porté de décembre, et 37 épisodes en TRAIN). Les jours ne sont pas assimilés à autant de publications indépendantes.

| Bras | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Première lecture | 55,161 % | 54,410 % |
| Révision du mois précédent | 53,948 % | 52,564 % |
| Âge depuis disponibilité | 55,308 % | 53,114 % |
| Première lecture retardée d’une édition | 46,551 % | 51,498 % |

En 2021 le niveau ne change que 17 décisions, 6 réparations et 11 dégradations ; Q05 de l’écart −3,108 points par épisodes. Les révisions améliorent légèrement Brier (0,249799 contre 0,249992) mais aggravent les décisions (14 réparations, 26 dégradations) ; l’âge seul améliore lui aussi Brier, alors pas de preuve d’apport directionnel. L’exposition mensuelle ne suffit donc pas à sauver la règle : le test de capacité sur l’annonce limitait le support, celui-ci couvre tout le calendrier et reste négatif. Aucun candidat promu.

Rejeu `python check.py <CFNAI_2012_2018.xlsx> <CFNAI_2019_plus.xlsx> <TWIN_pre_2022.npz>`, empreintes fixées, réserve fermée.