# H1 : la bande terminale bouge, le signe du flux reste stable

Le [protocole gelé](PROTOCOL.md) est exécuté sur les trois lundis présélectionnés de novembre 2021 (hors pilote du 15). Le troisième jour se termine avec une dernière plage de 688 254 octets, **25 854 078 octets** au total, SHA-256 officiel `11a4081001727b4a0d478124c80d67500deb60b2ef7cc4caa63e0e102fab340f`. Le [comparateur](check.py) confirme 1 440/1 440 minutes appariées pour ce jour, en OHLC, volume et nombre de transactions, sur 1 624 768 exécutions. À 1 s / 5 s / 60 s de garde, la part de volume masquée est 0,0177 % / 0,0861 % / 0,9621 %, les bandes déplacées 2 / 8 / 14, les premiers paquets changés 0 / 1 / 1, aucun changement de signe du flux. Une bande disparaît à 5 s et 60 s ; compte séparé. 578 484 voisinages de même temps d’exécution, 847 minutes dont le premier volume est ambigu.

| Date | Exécutions | Minutes validées | Volume masqué à 60 s | Bandes déplacées / 24 | Premiers paquets changés / 24 | Signes de flux changés |
|---|---:|---:|---:|---:|---:|---:|
| [1er nov.](DAY_01.md) | 1 472 636 | 1 440 | 2,36 % | 13 | 4 | 0 |
| [8 nov.](DAY_08.md) | 2 349 581 | 1 440 | 1,32 % | 9 | 1 | 0 |
| 22 nov. | 1 624 768 | 1 440 | 0,96 % | 14 | 1 | 0 |

**Résultat structurel :** l’écart attendu est reproduit sur les trois journées. Médiane : 13 bandes déplacées contre un premier paquet changé. En agrégé dans ces seuls lots (4 320 minutes et 5 446 985 exécutions), 36 des 72 bandes se déplacent et six premiers paquets changent. Rien n’atteste la latence de réception ni le transfert à une autre place. Aucun score n’est mesuré avec ce si petit nombre d’origines et la cible Bitstamp n’a pas changé. Pour un prochain test H+1, comparer le flux, les bandes tardives et une version sous garde sur une fenêtre de dates continues, mêmes origines et témoins de couverture. Exiger un gain contre CUT plutôt qu'un simple changement de descripteur. Réserve fermée.
