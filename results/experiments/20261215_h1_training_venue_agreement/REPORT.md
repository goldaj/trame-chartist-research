# H+1 · Écarter les étiquettes discordantes à l'apprentissage ne suffit pas

En 2020, Bitstamp BTC/USD et Binance BTC/USDT donnent un signe opposé sur **483 des 8 724 heures** d'apprentissage appariées. L'amplitude médiane de ces mouvements est de **3,04 points de base** sur Bitstamp. Les retirer aide très légèrement par rapport à l'ajout appris sur tout l'échantillon, mais **ne dépasse pas CUT**. Rien ne change aux 8 759 origines BTC de 2021 dans l'évaluation.

| Ajustement de CUT | Précision équilibrée 2021 |
|---|---:|
| Aucun, CUT | **53,81 %** |
| Toutes les cibles appariées | 53,72 % |
| Seulement les signes concordants | 53,76 % |
| Même nombre retiré : plus petits mouvements | 53,65 % |
| Même nombre retiré : tirage au hasard par mois/classe | 53,72 % |

Le filtre « concordant » corrige 69 erreurs et en crée 73 face à CUT : −0,050 point, IC95 % par semaine −0,313/+0,214. Les quatre variantes réduisent légèrement le Brier (de 0,248218 à environ 0,24810), mais le témoin supprimant les plus petits mouvements est au même niveau que le filtre concordant. Pas de preuve que le nettoyage inter-places soit utile à la décision à H+1.

Étiquettes CUT exactement reconstruites sur TRAIN, aucune donnée Binance post-2020 nécessaire. Les trous et bougies mal horodatées sont exclus de TRAIN avant les ablations, dernière bougie d'entrée clôturée à t−1h et mutation hors fenêtre inopérante. Aucune réserve ni valeur unitaire. Rejeu `python check.py <archive historique> <CUT> <lecteur Bitstamp/Binance> <code du transfert ETH>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).