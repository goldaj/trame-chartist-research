# Ventes de détail US : heure d'été et séries révisées
[Protocole](PROTOCOL.md) · [Calcul du calendrier et des écarts](fixture.py), à partir des premiers paragraphes des communiqués d'[octobre](https://www2.census.gov/marts/adv2109.pdf), de [novembre](https://www2.census.gov/marts/adv2110.pdf) et de [décembre](https://www2.census.gov/retail/releases/historical/marts/adv2111.pdf), recoupés avec le [calendrier Census 2021](https://www.census.gov/economic-indicators/calendar-listview-2021.html).

| Communiqué UTC nominal | Origine H+1 au plus tôt | Origine J+1 au plus tôt | Avance / précédent révisé | Différence avec taux précédent révisé / initial |
|---|---|---|---|---|
| 15 oct. 12 h 30 | 13 h | 16 oct. 00 h | +0,7 % / +0,9 % | −0,2 / non apparié |
| 16 nov. 13 h 30 | 14 h | 17 nov. 00 h | +1,7 % / +0,8 % | +0,9 / +1,0 point |
| 15 déc. 13 h 30 | 14 h | 16 déc. 00 h | +0,3 % / +1,8 % | −1,5 / −1,4 point |

L'heure New York est la même, pas l'heure UTC. Les chiffres sont nominaux, pas des volumes réels ni des surprises. Le taux novembre n'est pas statistiquement différent de zéro d'après le communiqué. Pour un token événementiel conserver deux champs (nouvelle avance et correction du précédent), et ne jamais antidater la correction. Horloge officielle nominale, pas de preuve de réception effective ; aucune valeur de prix ni score ni accès à la réserve.