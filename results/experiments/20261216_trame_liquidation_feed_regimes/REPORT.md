# Liquidations BTC : une rupture de mesure en 2021, pas un signal validé

Audit de sources. Le [journal Binance](https://developers.binance.com/en/docs/products/derivatives-trading-usds-futures/change-log#2021-04-27) date au 27 avril 2021 le passage des flux publics USD-M et COIN-M à des instantanés au plus une fois par seconde, avec retrait des anciens endpoints historiques publics. La [spécification actuelle](https://developers.binance.com/docs/derivatives/usds-margined-futures/websocket-market-streams/Liquidation-Order-Streams) indique que le flux individuel publie le dernier ordre de liquidation dans la fenêtre. Un nombre de messages n'est donc pas un nombre d'ordres, et additionner directement leurs quantités à travers la rupture peut mesurer un changement du capteur.

Le [journal de collecte Coin Metrics](https://github.com/coinmetrics/product-docs/blob/master/docs/market-data/market-data-overview/market-liquidations.md) distingue quatre phases, spécifiques à son flux Binance :
1. Avant le 27 avril 2021 : observation de chaque liquidation selon le fournisseur.
2. Du 27 avril au 11 mai : trou de collecte.
3. De la reprise de mai jusqu'au changement du 31 août : quantités sous-mesurées et irrécupérables par ce chemin.
4. À partir du changement du 31 août : le collecteur utilise une quantité et un prix agrégés par intervalle. Cela ne transforme pas les messages en nombre d'ordres et ne qualifie pas les archives brutes d'un autre fournisseur.

Autres cassures documentées indépendantes de Binance : OKEx dédupliquait à tort certains doublons apparents avant le 21 septembre 2021 ; BitMEX était sous-mesuré avant le 20 septembre ; Bybit a connu une coupure fin septembre. Le mélange inter-plateformes ne supprime pas automatiquement ces ruptures.

## Conditions d'une expérience future

N'utiliser qu'un lot pré-2022 dont source, modalités d'acquisition, horloge d'arrivée, unités, trous et droit d'usage sont vérifiés. Écarter les journées de transition tant que l'heure exacte n'est pas établie. À chaque origine horaire, une fenêtre sans événement dans une capture saine et une fenêtre non couverte doivent être des symboles séparés. Un premier token peut coder le nombre de fenêtres d'une seconde avec événement et la part de fenêtres vendeuses, sans prétendre mesurer les volumes exhaustifs. Préfixer l'identité de la méthode de collecte et tester d'abord les deux régimes séparément, contre CUT à origines identiques et un témoin retardé, en exigeant un gain au-delà des bascules attendues du capteur. Ne jamais fixer de seuil à partir d'une période de rupture.

Aucune archive historique téléchargée ni qualifiée dans cet audit. Aucun score, aucune donnée 2022–2026, aucun changement au bot.
