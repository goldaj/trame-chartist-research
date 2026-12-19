# Prime Binance BTCUSDT : 72 heures intactes, reçu historique inconnu

[Protocole](PROTOCOL.md) · [Code](check.py). Les trois ZIP et leurs fichiers CHECKSUM officiels ont répondu HTTP 200. Deux exécutions identiques, SHA-256 concordante pour 3/3 :

| Date UTC | Lignes | SHA-256 |
| --- | ---: | --- |
| 2020-02-03 | 24 | `bbf5e4cb393988232feb3a18ff943a7574dc3af5c3efe0b9ba4ea5bb1e620e99` |
| 2021-01-04 | 24 | `f20520b9629ddcf58c086be750c5c86845b73f4583321c779b2900333b5421e4` |
| 2021-12-06 | 24 | `ba28d0d79a918226b2f411503a338d5a34e357878653d6abef5c1c512a6389a1` |

Aucun trou, doublon, horaire hors grille ou anomalie OHLC. **72/72** horodatages de fin à `ouverture + 3 599 999 ms`, soit 1 ms avant l’heure suivante. Cela ne prouve pas une publication une milliseconde avant la décision. Le fichier ne contient pas d’heure de réception locale. À titre d’arithmétique, si on garde seulement les 72 fins d’heure testées et retarde le premier usage de chaque bougie de 1 h entière après la fin calendaire, on peut associer 69/72 origines au plus (23/24 par jour isolé), sans prouver aucune réception.

La prime des perpétuels n’est ni le financement payé ni le prix spot. **Aucune heure de réception qualifiée**, donc pas de backtest. Reproduction : téléchargement public `data/futures/um/daily/premiumIndexKlines/BTCUSDT/1h/BTCUSDT-1h-AAAA-MM-JJ.zip` et suffixe `.CHECKSUM` depuis [l’archive Binance](https://github.com/binance/binance-public-data/blob/master/python/README.md), puis `python check.py <dossier>`. Les cotations individuelles et données de réserve ne sont pas publiées.
