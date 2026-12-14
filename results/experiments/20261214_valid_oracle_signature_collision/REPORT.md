# VALID · Plus le vote est détaillé, plus l’oracle peut mémoriser les réponses

Protocole préalable bb0ca74264a1bb9f67b31b9aaa5acb9ce45b1537. Menus gelés (235 H+1 / 209 J+1), TRAIN 2017–18, MONITOR 2019–21. Témoin 55,964 % H+1 (26 279) et 55,062 % J+1 (1 095). Plafond sans aucune restriction d'interprétation : **90,872 % H+1 et 97,686 % J+1**, un choix après coup à chaque origine. Il ne faut pas confondre ces scores du menu avec ceux d'un routeur.

| Horizon, description du désaccord | Plafond par signature, choix après coup | Plafond si déjà vue ≥20× en TRAIN | Routeur fixé en TRAIN |
|---|---:|---:|---:|
| H+1, nombre | 56,935 % | 56,179 % | 55,739 % |
| H+1, 10 votes | 59,035 % | 56,364 % | 55,796 % |
| H+1, 235 votes | 65,622 % | 56,123 % | 55,862 % |
| J+1, nombre | 65,522 % | 56,220 % | 53,351 % |
| J+1, 10 votes | 72,122 % | 55,516 % | 54,956 % |
| J+1, 209 votes | 92,334 % | 55,062 % | 54,527 % |

**935/1 030 désaccords J+1** ont une signature complète jamais vue en TRAIN (90,8 %) ; **5 153/20 475** à H+1 (25,2 %). Ce sont des nombres de cas, pas de signatures. Le bilan ne prouve pas qu'un autre modèle ou une autre représentation soit plafonné à ces valeurs : il montre la fragilité d’un routage à correspondance exacte. Un sélecteur peut toujours changer de choix à chaque origine, sans période imposée. L’axe utile est de trouver des descriptions **comparables entre périodes** qui distinguent les corrections sans apprendre une signature par jour. Aucun seuil atteint par un modèle causal, et réserve intacte.
