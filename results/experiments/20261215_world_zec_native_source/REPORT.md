# WORLD · ZEC/USDT au comptant : couverture quotidienne vérifiée partielle

[Code de contrôle](check.py) · [Métriques et empreintes](metrics.json) · [Protocole](PROTOCOL.md)

Sur 24 mois d'archives [Binance](https://github.com/binance/binance-public-data#spot), 17 archives et 12 fichiers d'empreinte ont pu être récupérés après une relance bornée. Huit mois disposent des deux et passent tous les contrôles : **92/366 jours en 2020 et 151/365 en 2021**, 241 paires UTC consécutives sur 243 clôtures. Aucun jour ne manque **dans ces huit mois validés** ; les autres mois sont non vérifiés, pas déclarés absents de l'exchange. Les délais réseau affaiblissent la collecte, pas l'intégrité des mois contrôlés. Aucun fit ni score ; aucun accès à la réserve.

Il s'agit des bougies D1 publiées, une source à comparer aux clôtures reconstruites qui ont déjà servi à [évaluer ZEC en 2020](../20261211_d1_zec_2020_replication/REPORT.md). L'intérêt est de contrôler la cohorte, pas de lancer à nouveau la même règle. Repli possible : archives H1 épinglées si regagnées et comparaison des seuls jours mutuellement vérifiés, en exigeant 24 heures valides par journée. Comme toujours, le timestamp UTC du marché n'est pas une preuve d'heure de réception live.

Rejeu : `python check.py <dossier des ZIP et CHECKSUM>`. Aucun prix ni résultat par cas dans ce dépôt.