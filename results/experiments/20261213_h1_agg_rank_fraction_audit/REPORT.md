# H1 : le rang interne ne se déduit pas de la multiplicité

[Protocole avant essai](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Rejeu : `python check.py BTCUSDT-trades-2021-11-01.zip BTCUSDT-aggTrades-2021-11-01.zip`, avec CHECKSUM brut adjacent. Les deux digests sont vérifiés et les 1 472 636 exécutions sont recomptées.

Sur **121 190 paquets à plusieurs exécutions**, aucun des trois seuils de fraction de volume n'a un rang fixé par les seules [bornes](../20261213_gram_packet_rank_bounds/REPORT.md). La largeur moyenne de l'intervalle de rang vaut **1,871** (écart max−min) à chacun des trois seuils, aucune violation observée. Le témoin à tailles égales donne :

| Fraction du paquet | Rang exact du témoin | Erreur absolue moyenne du rang | Vrai passage à l’ouverture du paquet | Vrai passage à la fin du paquet |
|---|---:|---:|---:|---:|
| 25 % | 60,32 % | 0,518 | 60,87 % | 26,45 % |
| 50 % | 42,58 % | 0,695 | 38,96 % | 44,75 % |
| 75 % | 66,62 % | 0,440 | 19,05 % | 67,77 % |

L’identité d’horloge observée lors du pont de novembre ne rend donc pas reconstructible une ponctuation au rang de passage. Un token à intervalle de rang peut rester honnête, mais à ces seuils il ne fournit pas de point exact pour un paquet multiple. Limites : fractions locales choisies avant mesure, unité de stockage de (10^{-8}) BTC seulement (pas une borne par ordre du carnet), un jour, et fraction calculable après fermeture. Aucune valeur prédictive ni extrapolation de fréquence, réserve fermée.