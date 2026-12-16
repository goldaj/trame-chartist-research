# H+1 — Décembre 2019 aide la chauffe ETH, pas la direction sur l’année

| Déphasage ETH/BTC à H+1 | Froid | Décembre 2019 ajouté | CUT |
|---|---:|---:|---:|
| Janvier 2020, 744 h | 57,233 % | 57,885 % | 57,765 % |
| Premier semestre 2020, 4 344 h | 55,072 % | 55,185 % | 56,220 % |
| Année 2020, 8 760 h | 55,912 % | 55,966 % | 56,830 % |
| Année 2021, 8 760 h | 53,380 % | 53,380 % | 53,807 % |

**728 origines admissibles de chauffe**, contre zéro avant. En janvier, 734 probabilités et 61 décisions du déphasage changent. Le Brier janvier s’améliore pour les trois versions (déphasage 0,244074 → 0,241593), ce qui suggère surtout un avantage du démarrage avec historique sur ce mois. Le témoin circulaire chauffe aussi mieux en Brier, bien que son score de direction janvier baisse de 58,086 à 57,633 %. Sur 2020 la hausse de direction du déphasage est de +0,055 point et ne comble pas l’écart à CUT. Pas d’inférence confirmatoire depuis un seul mois.

Contrôle au bit près : les trois paires de sorties sont identiques dès février 2020 ; dernière différence 31 janvier à 13 h UTC de clôture cible. C’est attendu avec une fenêtre de trente jours, et il ne s’agit pas d’un entraînement à mémoire permanente. Les bras froids reproduisent [le pilote](../20261216_h1_eth_relative_lead_tokens/REPORT.md). Rejeu `PYTHONPATH=. python check.py parent.py loader.py`, [archive de chauffe vérifiée](../20261216_world_eth_quote_history_pretraining/REPORT.md) dans `world_0416_eth_archive`. Aucun lot réservé ouvert.
