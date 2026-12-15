# J+1 — Épisodes croisés ETH/BTC et BTC/USDT : le gain change de signe selon le semestre

| Précision directionnelle équilibrée BTC/USD | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| TWIN | **56,95 %** | 54,48 % |
| Type chronologique des épisodes | 52,89 % | **55,74 %** |
| Inverser le deuxième chemin déjà observé | 51,39 % | 52,37 % |
| Durées sans syntaxe | 55,19 % | 55,14 % |
| Recalibration sans token | 52,96 % | 53,42 % |

Le candidat perd **4,06 points** au premier semestre [−7,54 ; −0,21], puis gagne **1,27** [−2,25 ; +4,12] au second, où il corrige six décisions et en dégrade quatre. Contre le chemin inversé, le deuxième écart est positif (+3,37 points, IC [+1,18 ; +5,22]), mais pas répliqué et l’intervalle contre TWIN contient zéro. La syntaxe fait à peine mieux que la durée au deuxième semestre et moins bien au premier ; le Brier est plus mauvais que celui de TWIN dans les deux lots.

Sur support complet des deux flux : 177/181 et 181/184 jours. Tokens (disjoint, imbriqué, croisé, non résolu) : **91/8/6/72** puis **72/6/13/90**. Une simultanéité reste non résolue pour l’ordre ; aucune frontière avant d’observer une transition. Les archives de 48 mois-paires sont vérifiées, les bougies aux clôtures non standard exclues, et les deux paires partagent Binance. Fenêtres UTC et invariance par troncature vérifiées ; aucun cas réservé. Rejeu avec `PYTHONPATH=. python check.py base.py dossiers_ETHBTC dossiers_BTCUSDT` et verrou D1, un fil. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
