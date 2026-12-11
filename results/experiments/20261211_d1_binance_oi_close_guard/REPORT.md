# Intérêt ouvert Binance J+1 : garde de clôture sans test de direction

Sur les [cinq jours d'archives USD-M déjà épinglés](../20261211_world_binance_metrics_first/REPORT.md), comparer le signe entre la première observation UTC et le dernier point avant minuit à cinq retards fixés : 5, 15, 30, 60 ou 120 minutes. Refuser un point absent au lieu de remplir. La première observation du jour est historique par rapport à l'origine de prévision, pas une preuve de l'heure de réception du dernier point.

Les deux signes (quantité et notionnel) concordent sur **5/5 jours pour chacune des cinq gardes**. Porter la marge de 5 à 120 minutes ne change aucun des cinq signes de quantité ou du prix implicite. Ne pas compter les cinq gardes comme cinq marchés, ou la quantité et le notionnel comme deux capteurs sur cet échantillon. C'est uniquement une vérification d'entrée : la disponibilité historique effective reste non attestée et cinq dates disjointes ne permettent ni fit ni validation.

Rejouer `python audit.py cache/*.zip`. Source Binance Vision, statistiques dérivées sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ; recherche non commerciale, aucune série individuelle redistribuée ni intégration au bot.
