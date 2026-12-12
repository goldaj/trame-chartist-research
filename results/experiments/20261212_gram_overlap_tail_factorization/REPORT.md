# GRAM — Un ratio entre fenêtres décalées peut renverser le signe commun

[Protocole](PROTOCOL.md) 1cd18b6. `python check.py`, fractions exactes, 8 contrôles réussis. Fixture : BTC mesure de 0 à 4, or de 2 à 6. Sur leur intersection [2,4], BTC passe de 100 à 102 et l'or de 100 à 98 : relatif **+4,08 %** (51/49). En divisant les rendements des fenêtres intégrales, on obtient **−8,93 %** (51/56), grâce aux facteurs hors intersection, pas à une opposition sur les mêmes heures.

Le mot doit donc séparer signe synchrone et queues hors intersection, ou rendre « inconnu » si un point est manquant, futur, ou si les fenêtres sont disjointes. Le code teste la recomposition exacte, l'inversion unités/actifs, et l'invariance aux prix après décision. Un proxy ouvert en continu peut satisfaire ces coupes sans prouver que l'or de séance est observable à ces instants. Cette construction ne traite ni le changement de numéraire, ni la prédiction de direction. Aucun prix réel ; réserve fermée.
