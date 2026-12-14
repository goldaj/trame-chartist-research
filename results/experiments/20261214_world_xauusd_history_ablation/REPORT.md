# XAU/USD · Étendre l’historique aide sur l’heure, mais pas sur la séance dans ce rejeu

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réplication exacte du pilote entraîné en 2020 ; toutes les lignes évaluées sur les mêmes **2 986 heures / 159 séances** de 2021. BA, en % :

| Historique TRAIN | H+1 rendements | H+1 + grammaire | J+1 rendements | J+1 + grammaire |
|---|---:|---:|---:|---:|
| 2020 complet | 52,113 | 52,315 | 54,189 | 53,855 |
| 2018–20 complet | 52,926 | 53,159 | 46,480 | 46,145 |
| 2018 apparié | 50,686 | 50,719 | 48,638 | 48,057 |
| 2019 apparié | 53,047 | 53,041 | 54,683 | 51,569 |
| 2020 apparié | 50,276 | 50,539 | 48,272 | 46,464 |

**H+1 :** passer de 2 899 à 7 676 exemples améliore de 0,813 point le témoin rendements et de 0,844 point la grammaire. La borne mensuelle basse du gain de cette dernière reste **−0,228 point**. À historique long identique, la grammaire n’ajoute que **0,234 point** (81 réparations, 74 dommages ; borne −0,337). L’amélioration nominale vient donc surtout du changement d’entraînement, pas du découpage.

**J+1 :** le modèle simple perd **7,709 points** quand son historique passe de 158 à 476 exemples, et la grammaire ne le rattrape pas. Les TRAIN appariés par mois (2 110 heures ou 145 séances) diffèrent aussi : à effectif et distribution mensuelle fixés, la période ou les observations choisies comptent. Ce contraste n’isole pas un régime causal et ne permet pas de choisir le millésime gagnant après coup. Pour le prochain vrai contrôle, choisir une autre période intacte autorisée et fixer la règle de sélection du TRAIN avant de lire les cibles.

Rejeu : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_DES_QUATRE_ZIP`. Bid XAU/USD distinct de GLD/PAXG ; pas de prix, cas individuels, résultats BTC ou réserve.
