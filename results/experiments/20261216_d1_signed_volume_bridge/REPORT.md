# D1 — Le parcours du volume signé ne fait pas mieux que son solde

| Bras | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | **56,652 %** | **55,698 %** |
| Jour + solde du volume signé | 55,573 % | 54,506 % |
| Pont en deux demi-journées | 55,144 % | 52,073 % |
| Pont après rotation de huit heures | 53,874 % | 51,951 % |

La rotation change le symbole horaire agrégé 308 jours en 2020 et 314 jours en 2021. Malgré cette différence d'encodage, le pont ne dépasse ni TWIN ni le solde. En 2021, son effet sur les probabilités est négatif face au solde (gain Brier −0,003982, intervalle par mois [−0,007828 ; −0,000143]). Le solde seul fait mieux que TWIN en Brier descriptif sur les deux lots (0,240382 / 0,247674 contre 0,243257 / 0,249911), mais les deux intervalles incluent zéro et le gain directionnel est négatif.

Le volume est signé par la forme OHLC de chaque heure, ce n'est pas le volume agressif mesuré sur les transactions. Le pont est entièrement connu à la clôture du jour utilisé et ne lit pas la cible. Marqueur UTC et fixtures passés; 1 075 jours TRAIN, réserve fermée. Commande : `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, [référence d'horloge](../20261216_valid_j1_majority_threshold_uncertainty/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
