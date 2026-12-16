# VALID — À J+1, trouver un historique n’est pas le dernier obstacle

| Plafond avec réponse, en gardant TWIN hors du groupe admis | 2020 | 2021 |
|---|---:|---:|
| Tous désaccords | 74,531 % | 65,712 % |
| Assez d’exemples historiques | 70,161 % | 61,326 % |
| Le routeur a choisi un expert | 65,170 % | 56,232 % |
| Le routeur a changé la direction | 63,235 % | 55,965 % |
| **Routeur causal effectivement émis** | **58,048 %** | **54,280 %** |
| TWIN | 56,652 % | 55,698 % |

En 2021, l'historique est suffisant sur 51 des 87 jours de désaccord et laisse encore **21 réparations rétrospectives** possibles (20 hausses, 1 non-hausse). Le passage à la sélection d'un expert en laisse **2**, puis **1** avec les directions changées. Le plus grand étranglement de ce routeur est donc après le minimum d'observations (−5,094 points de plafond lors du choix d'un expert), pas seulement un manque d'historique. Avec sept jours de retard, le plafond sur l'historique suffisant est 61,580 % et retombe au même 56,232 % après acceptation de l'expert. **Rien ne suggère de baisser aveuglément le seuil** : les réparations sont comptées en connaissant la réponse et les bascules à l'aveugle peuvent aggraver le résultat. Cette décomposition est complémentaire de [l'audit de budget](../20261216_valid_j1_router_repair_damage_budget/REPORT.md), qui limitait seulement leur quantité.

Même routeur et même menu, 366+365 jours, contrôles d'horloge et de mutation future passés. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py pression.py volume.py parent.py loader.py` depuis racine de données gelées avec chemins adaptés. Parents épinglés, réserve fermée, aucun 60 % prédit.