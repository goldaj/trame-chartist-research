# WORLD · Le contexte crypto ne donne pas de gain stable pour PAXG natif

Cible **PAXG/USDT au comptant, H+1**, pas l’or spot en USD, ni GLD ni le BTC. Sur 8 651 heures communes en 2021, retirer un proxy de mouvement USDT avant de calculer les interactions avec BTC n’améliore pas la prévision de forme de façon stable. Il n’y a pas de rétroprojection de PAXG avant septembre 2020.

| Bras | S1, 4 283 h | S2, 4 368 h |
|---|---:|---:|
| Constante | 50,00 % | 50,00 % |
| PAXG seul | 50,81 % | 51,62 % |
| + USDC | 50,85 % | 51,53 % |
| + USDC et BTC, additifs | 51,12 % | 51,21 % |
| + Relations nettes du proxy USDC | 51,26 % | 51,36 % |
| Témoin : relations avec BTC et USDC retardés | 51,40 % | 51,88 % |

Le vrai bloc de relations corrige 378 prédictions et en dégrade 357 au S1 (écart vs PAXG seul +0,45 pp, IC hebdomadaire −0,65 à +1,67), puis 263 et 287 au S2. Le témoin à relations retardées bat la vraie relation en BA sur les deux lots et a un Brier plus mauvais que PAXG seul dans les deux. Ni amélioration prédictive démontrée ni mesure d’un effet causal du BTC sur l’or. Les 596 égalités de clôture sont dans la classe non-hausse, comme annoncé.

[Protocole](PROTOCOL.md) fixé au commit `4a6ab3dfeb8e3eec8dcfcc2f6528780016d39290`. TRAIN 2 869 heures 2020; 8 651 cas communs sur 8 735 trajectoires natives avec deux clôtures. 48 archives et leurs empreintes; mutation t et lacunes vérifiées, toutes les variables ont au moins une heure de marge. Rejouer `python check.py <archive-PAXGUSDT> <archive-BTCUSDT> <archive-USDCUSDT>`. [Comptes](metrics.json), [code](check.py). Réserve fermée.