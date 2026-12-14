# J+1 · Différence des âges FIFO/LIFO : six réparations, onze erreurs ajoutées

Sur **365 jours 2021**, le vote d’âge est non nul 190 fois, mais change 17 décisions seulement. **54,320 %** de précision équilibrée contre **55,698 %** pour TWIN, écart −1,377 point (intervalle par blocs de sept jours [−3,293 ; +0,527]). Les témoins « tous les soldes » (261 jours actifs) et fréquences gelées en TRAIN (192 jours actifs) choisissent zéro et restituent TWIN. La porte sensible à l’ordre ne sélectionne donc pas de meilleures corrections sur ce lot.

Sources : clôtures BTC/USD Bitstamp, pas de 3 h, jours d'origine UTC. Le témoin aléatoire approche les fréquences par amplitude, pas les dates ; il n'est pas une preuve d’indépendance. Trois préfixes recalculés, 3 fixtures UTC. Pas de flux agressif mesuré ici, ni modification de la réserve.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json) · [UTC](utc_fixtures.json).
