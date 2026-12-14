# WORLD : coûts d’un code binaire sur des marchés déséquilibrés

Coût A−B en bits par heure, zéro lorsque l’un des signes est neutre. Un coût négatif fait croître l’avantage de A. Pas de scores associés.

| Paire | Concordance 2020 | Coût 2020 | Concordance 2021 | Coût 2021 |
|---|---:|---:|---:|---:|
| BTC/ETH | 84.19 % | -1.04290 | 83.53 % | -1.02310 |
| BTC/USDC | 34.84 % | 0.17173 | 31.28 % | 0.09070 |
| ETH/USDC | 35.37 % | 0.15221 | 31.40 % | 0.08704 |

La fréquence de concordance seule n’impose pas le coût moyen : chaque signe conjoint apporte un nombre de bits différent. Pour BTC/ETH, la différence de coût ne se comporte pas comme le flux synthétique équilibré ; une dérive négative moyenne explique pourquoi l’état cumulatif peut rester longtemps d’un seul côté. Une correction par le seul millésime TRAIN peut être testée, mais ne permet pas d'attribuer un pouvoir prédictif à l’horloge. Les agrégats mensuels et semestriels par signe n’utilisent aucune réponse future. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
