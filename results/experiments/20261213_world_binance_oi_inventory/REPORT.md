# WORLD · Continuité des fichiers OI : catalogue non obtenu

Les deux requêtes de catalogue filtrées par préfixe exact USD-M BTCUSDT pour **2020** et **2021** n’ont pas fourni de réponse HTTP depuis le cloud (`URLError`, temporisation bornée). L’accès aux mêmes URLs filtrées via l’index web n’a pas non plus fourni de page XML lisible. **Aucune date n’a été inventoriée par cette méthode.** Ce n’est ni une liste vide, ni une preuve de fichiers absents.

La [collection publique](https://github.com/binance/binance-public-data) et la [qualification ponctuelle antérieure](../20261211_world_binance_metrics_first/REPORT.md) restent les points de départ. Le [scénario continu H+1](../20261213_h1_binance_oi_support_budget/REPORT.md) reste hypothétique. Un prochain contrôle peut tester en lots modestes des objets individuels par les URLs déjà attestées `data.binance.vision`, dates fixées et [empreintes du fichier](../20261211_world_binance_metrics_first/REPORT.md), sans répéter la route S3 en l’état. Des objets présents ne qualifieraient encore ni l’heure de réception de `create_time`, ni les lacunes de cinq minutes, ni les champs de ratios. L’horodatage de dernière modification d’un objet ne remplace jamais l’horodatage de première publication.

[Protocole](PROTOCOL.md) · [Code](inventory.py). Aucune valeur de marché téléchargée, aucun score ou accès à la réserve.
