# Bitstamp : 45 labels raccordés, un bas horaire diverge
 
[Protocole avant test](PROTOCOL.md) · [Code](check.py) · [Agrégats](aggregate.json).
 
Trois réponses HTTP 200 Bitstamp, **2 880 minutes**, grilles sans trous. Référence H1 d’octobre lue en cache, sans requête supplémentaire.
 
| UTC | Heures | Open première cellule | Open premier échange | Haut | Bas | Clôture et volume | Signes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 octobre, 00–16 | 16 | 16 | 16 | 16 | 16 | 16 | 15/15 |
| 22 octobre, 00–16 | 16 | 13 | 16 | 16 | 15 | 16 | 15/15 |
| 29 octobre, 00–16 | 16 | 16 | 16 | 16 | 16 | 16 | 15/15 |
 
Les **45/45 signes** concordent avec l’archive précédemment reliée à la banque ; le témoin décalé concorde sur **21/42**. La cohorte OHLCV **ne passe pas intégralement** : même avec l’ouverture au premier échange, un bas diverge le 22. Conserver cette différence et ne pas traiter les 48 heures comme un seul lot homogène pour un témoin natif. Aucun remplissage ni règle changée ; pas d’inférence sur la cause de la divergence.
 
Deux exécutions identiques de `python check.py DOSSIER_RACINE` sur les mêmes octets. Les requêtes se reproduisent avec les champs du protocole en fixant `start` à 00:00 UTC, `end` à 15:59:59 UTC et `exclude_current_candle=true` ; l’archive H1 exacte est requise. Aucun prix brut, aucun score prédictif, aucune preuve de disponibilité historique, réserve fermée.
