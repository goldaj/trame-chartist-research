# H+1 — Un jour BitMEX 2016 contient bien XBTUSD sur 24 heures

Le fichier officiel du 8 novembre 2016 (762 205 octets) correspond au préfixe déjà épinglé, contient 74 020 lignes pour 13 symboles, dont **6 153 cotations XBTUSD**, toutes avec meilleur achat et vente valides et écart positif. Le symbole apparaît dans les 24 heures. Sur les **24 coupures à t−5 minutes**, l'âge médian depuis la dernière cotation admissible est **22,4 s**, mais le maximum est **665,1 s** : au pire du lot, l'information avait donc **16 min 05 s** à l'origine de prévision. Il faut conserver l'âge et ne pas assimiler couverture horaire à fraîcheur.

Deux paires adjacentes ont le même timestamp (neuf décimales) mais des cotations différentes : ni le prix ni le volume ne permettent de les départager causalement. Émission groupée ou règle explicite d'incertitude avant tout test, pas de dédoublonnage par le seul temps. Sur les 12 306 tailles positives, **5 621 sont multiples de 100** : le fichier 2016 ne peut pas être traité comme s'il suivait la règle de lot de juin 2021.

Les horodatages du fichier couvrent bien la date sélectionnée et les lignes du contrat sont chronologiques ; ce n’est pas une preuve d'heure de réception. Il faut maintenant un petit lot où la réception du message brut est horodatée indépendamment et une preuve de couverture avant fit. Aucun prix redistribué, aucune cible BTC importée pour ce pilote, aucune réserve. Rejeu des agrégats identique.

[Source officielle](https://public.bitmex.com/data/quote/20161108.csv.gz) · [Protocole](PROTOCOL.md) · [Code](audit.py) · [Empreinte et agrégats](metrics.json).
