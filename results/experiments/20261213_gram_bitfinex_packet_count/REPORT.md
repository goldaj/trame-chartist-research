# GRAM · Les tickets ne sont pas les paquets

Sur **44 fenêtres Bitfinex**, les 32 070 exécutions donnent **17 635 paquets milliseconde** et **6 765 paquets seconde**. À chaque regroupement, la somme des volumes signés est exactement conservée. Ce qui change, c'est le résultat du vote quand chaque paquet compte pour une voix : le signe diffère du vote par ticket dans **5 fenêtres à la milliseconde**, et **10 à la seconde**. Le volume net s'oppose au vote par ticket dans 12 fenêtres, et au vote par paquet milliseconde dans 17.

Déplacer la grille des secondes de 500 ms change deux signes sur 44 (dont une inversion stricte). Les paquets mixtes passent de 21 à la milliseconde à 924 à la seconde, vs 906 sur la grille décalée. Le test synthétique montre qu'un fractionnement en plusieurs tickets au même instant peut inverser le vote par ticket sans affecter le vote en paquets. Cela ne prouve ni l’existence de fractionnements précis ni qu’un paquet est un ordre, et ne constitue pas un score directionnel. Conserver l’unité du vote comme champ explicite, ne pas interchanger volume, ticket et paquet ; garder la deuxième grille comme témoin en cas de fit ultérieur.

Archives contrôlées, deux replays identiques et aucune cible ou réserve lue. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).
