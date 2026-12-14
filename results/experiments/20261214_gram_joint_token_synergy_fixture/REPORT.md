# GRAM · Le joint n’est meilleur que si l’interaction existe et se transporte

Moyennes de 64 répétitions, **128 exemples TRAIN** et **20 000 TEST** dans chaque répétition. La cible reçoit 25 % d’inversions indépendantes dans les trois mondes informatifs.

| Monde simulé | Facteurs | Couple AB + C | Joint ABC | Joint replié à 50 % |
|---|---:|---:|---:|---:|
| Un seul signe utile | 74,93 % | 74,93 % | 73,76 % | 74,72 % |
| Interaction AB seule | 50,30 % | **74,84 %** | 73,84 % | 70,65 % |
| Interaction ABC seule | 49,91 % | 49,97 % | **73,83 %** | 70,51 % |
| Interaction ABC, 3e capteur inversé au TEST | 50,13 % | 49,95 % | **26,15 %** | 29,44 % |
| Sans signal | 49,96 % | 49,99 % | 49,93 % | 49,94 % |

Le cube gagne quand l’information est réellement dans les trois composantes, mais il souffre si la convention du troisième champ change. Par exemple dans ce cas le Brier du joint passe **0,19845 → 0,41173**. Les facteurs seuls n’y voient pas le signal, le repli atténue certains dégâts au prix d’une dilution du signal stable. Ce test prouve que le code sait détecter une interaction quand elle existe dans un mécanisme construit. Il ne prouve pas qu’elle existe dans le token monde BTC/ETH/PAXG, dont [le premier cube réel](../20261214_d1_three_asset_joint_factorized_token/REPORT.md) ne fait pas mieux que les témoins. `node run.js`.
