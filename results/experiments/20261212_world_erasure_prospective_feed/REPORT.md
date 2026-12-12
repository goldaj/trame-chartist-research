# Validation indépendante du candidat J+1 : quelles données peuvent être connues à temps ?

Le [candidat BTC/ETH/PAXG](../20261212_d1_source_erasure_asset_pilot/REPORT.md) est gelé. Une validation prospective hors 2022–26 est envisagée, pas lancée par cette note. Aucun cours récent ni clé de compte consulté.

| Bloc préfixé | Contrat d’entrée à vérifier |
|---|---|
| BTC/USD spot Bitstamp | API OHLC publique, `step=3600`, `exclude_current_candle=true`, timestamp de début + 3 600 s. Conserver le timestamp de réception et reconfirmer les 24 clôtures de chaque jour UTC. [Spécification](https://www.bitstamp.net/api/) |
| ETH/USDT et PAXG/USDT spot Binance | API kline publique, UTC, ouverture et fermeture explicites, mappage valide `close_ms+1=open_ms+3 600 000`, volume de base positif, aucune substitution par une autre place. [Spécification](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market) |
| Archives Binance Vision | Arrivent après la séance ; utiles pour comparaison d’intégrité et test historique, pas comme preuve d’une réponse reçue avant le pronostic. [Cadence officielle](https://github.com/binance/binance-public-data#readme) |

Pour les paquets multi-actifs, la dernière bougie doit finir au plus tard à **T−1 h** et avoir été effectivement reçue avant le gel de la décision à T. Une reprise après délai garde l’origine manquante (pas de réinjection rétroactive, pas de rapprochement à l’heure voisine). Journal minimal : code d’instrument, horloge source, réception UTC, hash des champs utilisés, statut de chaque paquet et empreinte de la décision. Les cours et pronostics ne sont pas publiés. Les pages de documentation décrivent l’interface, **pas** la latence réelle ni l’accès depuis le cloud.

**Point bloquant à résoudre avant le départ** : le classifieur publié combine la correction gelée avec **TWIN**, plus le rendement du dernier jour BTC clos à T. Le fichier historique de prédictions TWIN n’est pas un moteur prospectif. Il faut reproduire ce moteur et son seuil hors échantillon, vérifier le BTC à minuit (pas la 23e bougie ni une bougie future), spécifier à l’avance une échéance de décision mesurée si la toute dernière clôture arrive après T, et publier une politique commune sur tous les cas et les manques. Remplacer TWIN par un autre modèle ou enlever le rendement changerait le candidat.

Après vérification, préenregistrer horizon de collecte, critères d’admissibilité, plan en blocs et règle d’arrêt à 60 % avant de voir la moindre cible du nouveau lot. Aucune récupération de valeurs 2022–26, aucune commande de marché, pas de plan payant. Cette qualification ne démontre ni l’accès opérationnel ni une amélioration prédictive.