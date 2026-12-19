# Le témoin à clôtures seules et le témoin OHLC ne filtrent pas les mêmes cas

[Protocole](PROTOCOL.md) · [Code](check.py). Deux rejeux `python3 check.py` identiques. Quatre bougies synthétiques contiguës, 13 formes, 85 683 tentatives dont 6 591 échanges de formes identiques, exclus du tableau. Pour les 79 092 autres, aucun défaut de continuité, d’OHLC interne, de somme des volumes ou de réversibilité.

| Clôtures seules | OHLC agrégé des bougies | Échanges | Rythme changé |
| --- | --- | ---: | ---: |
| Rejet | Rejet | 16 626 | 9 820 |
| Rejet | Admis | 13 118 | 4 580 |
| Admis | Rejet | 11 784 | 1 472 |
| Admis | Admis | 37 564 | 8 448 |

**Aucun filtre ne contient l’autre.** Une clôture intermédiaire peut atteindre l’ouverture initiale sans changer les extrêmes de la bougie agrégée ; inversement une mèche déplacée peut changer le minimum sans changer aucune clôture. Parmi les 50 682 échanges admis par le filtre OHLC, 12 168 touchent une des bougies sans volume : transporter sa forme et conserver le volume total ne conserve pas le volume par minute. Si cette conservation est nécessaire, en faire un témoin séparé. Ce calcul ne préserve pas un déroulement réel des transactions et ne mesure aucune fréquence de marché. Aucun prix réel, candidat, score directionnel ni accès à la réserve.
