# H1-685 SWAPCALENDAR — l’observation reste mercredi, pas la publication

[Protocole](PROTOCOL.md) gelé avant lecture (aec8ec5d2b8d49b0e554beec7844e0d818e85674). Suite de [H1-684](../20261208_s3r_exotic_swapfundingclock/REPORT.md), sans test BTC. Six dates fixées ; quatre éditions trouvées pour Table 1, deux dates du mercredi sans édition vérifiée. Le vendredi suivant est un **témoin d’horloge**, sans remplacement des données fixées. Le [calendrier Fed](https://www.federalreserve.gov/releases/h41/) confirme la règle générale du jeudi et son report possible ; sa vue texte ne suffit pas pour prouver l’absence à elle seule.

| Édition vérifiée | Observation | Première H1 retenue UTC | Écart vs jeudi 21 h UTC | Swaps/crédit, moy. / mer. (pb) |
|---|---|---|---:|---:|
| [2021-11-04](https://www.federalreserve.gov/releases/h41/20211104/h41.pdf) | 2021-11-03 | 2021-11-04 21:00 | 0 h | 0.389 / 0.389 |
| [2021-11-12](https://www.federalreserve.gov/releases/h41/20211112/h41.pdf) | 2021-11-10 | 2021-11-13 06:00 | 33 h | 0.383 / 0.380 |
| [2021-11-18](https://www.federalreserve.gov/releases/h41/20211118/h41.pdf) | 2021-11-17 | 2021-11-19 06:00 | 9 h | 0.318 / 0.307 |
| [2021-11-26](https://www.federalreserve.gov/releases/h41/20211126/h41.pdf) (témoin) | 2021-11-24 | 2021-11-26 22:00 | 25 h | — |
| [2016-11-25](https://www.federalreserve.gov/releases/h41/20161125/h41.pdf) (témoin) | 2016-11-23 | 2016-11-26 06:00 | 33 h | — |
| [2016-12-01](https://www.federalreserve.gov/releases/h41/20161201/h41.pdf) | 2016-11-30 | 2016-12-02 06:00 | 9 h | 2.668 / 3.041 |

Thanksgiving 2021 : observation le mercredi 24, publication officielle le vendredi 26 avec 16 h 30 ET imprimées. Comparée au témoin naïf, la première heure stricte est décalée de **25 h** (24 h de calendrier, 1 h de changement d’offset par rapport à une heure UTC estivale fixe). En 2016, vendredi confirmé mais heure non imprimée dans le PDF consulté : +33 h est une borne opérationnelle conservatrice, pas un délai de réception mesuré. Idem 12 et 18 novembre 2021 et 1er décembre 2016 : date attestée, heure non supposée. Les 4 et 26 novembre 2021 montrent deux offsets NY différents, pas une preuve de premier reçu. Sensibilité +1 h dans [les métriques](metrics.json).

Dans cette petite tranche, les parts Table 1 vérifiées sont 0,307 à 3,041 points de base ; pas d’estimation de signal et pas de série continue. Mieux vaut qualifier une chronologie d’éditions suffisante que multiplier artificiellement les observations par répétition horaire. Aucun accès aux cibles, à la réserve ni au marché.

Rejeu : `node research/token_grammar/swapcalendar_h1.mjs`, six cas et contrôles sur EDT, vendredi d’hiver et date seule. Le calcul répété produit un résultat identique ; aucun modèle.
