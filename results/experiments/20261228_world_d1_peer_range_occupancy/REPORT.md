# Occupation de plage multi-actifs J+1

64 ajustements, 355/720 origines TRAIN et 365/731 dates DEV sur les quatre actifs. Seize archives Bitstamp natives 2018–21 vérifiées, clôtures exactes Fraction, 384 fixtures d'alignement et 125 preuves par exemples d'invariance d'échelle. Deux replays identiques octet pour octet, SHA-256 métriques `e716893b0c0029d7eb14a331e804aef76384415860313f987f464c85d0f01ea0`. [Protocole avant résultat](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

| Actif | DEV | LAST | COUNT | OCC | OWN | ALIGN | LAG-OCC | LAG-ALIGN | ROT-ALIGN |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 51,255 | 52,249 | 51,636 | 51,155 | 51,122 | 50,690 |
| ETH | 2019 | 56,510 | 53,396 | 53,209 | 51,780 | 52,435 | 54,601 | 54,395 | 51,485 |
| XRP | 2019 | 58,100 | 56,689 | 57,496 | 58,092 | 56,735 | 56,938 | 56,727 | 57,247 |
| LTC | 2019 | 53,709 | 53,724 | 50,638 | 53,393 | 51,141 | 52,823 | 53,086 | 52,523 |
| BTC | 2020–21 | 57,362 | 59,011 | 55,863 | 57,482 | 55,765 | 53,838 | 54,239 | 55,364 |
| ETH | 2020–21 | 55,271 | 55,506 | 57,619 | 54,151 | 57,633 | 56,086 | 55,795 | 55,369 |
| XRP | 2020–21 | 56,684 | 57,538 | 55,639 | 54,867 | 55,685 | 55,571 | 57,208 | 56,012 |
| LTC | 2020–21 | 53,245 | 51,533 | 53,316 | 53,859 | 50,969 | 53,711 | 53,961 | 54,831 |

BTC 2020/21 : OCC 55,863 % et ALIGN 55,765 % contre COUNT 59,011 %, 169 et 165 changements ; bornes appariées −5,496 et −5,877 points. Les états de comptage diffèrent du retard sur 239/731 et l'alignement diffère de la rotation sur 60/731 : les champs ne sont pas constants mais n'améliorent pas la cible. COUNT retrouve le score antérieur (noter TRAIN légèrement raccourci par le support commun, et bootstrap de ce lot distinct). ETH ALIGN 57,633 % contre COUNT55,506 %, borne−0,134 point ; pas de transport en 2019. LTC OWN 53,859 % contre COUNT51,533 %, borne +0,428 point mais −0,903 face à LAST ; témoin ROT-ALIGN nominalement meilleur et borne négative vs LAST. Aucun gain transporté contre meilleur témoin.

Données Bitstamp pour recherche non commerciale, aucune preuve d'horodatage de première réception, pas de TWIN exact apparié, aucune nouvelle acquisition. Pas de prix brut, poids ni prévision individuelle publiée. DEV réemployés ; pas de sélection ni promotion, réserve fermée.
