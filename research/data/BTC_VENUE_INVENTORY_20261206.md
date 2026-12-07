# Inventaire utile à TRAME : historiques BTC par lieu de cotation

6 décembre 2026. Vérification des branches par défaut et releases pertinentes des dépôts accessibles, pas des copies locales non publiées ni des artefacts expirés. Historique intégral admissible pour les nouvelles explorations : avant 2022 ; ne pas ouvrir les réserves existantes. Conserver par source les identités instrument, devise, marché spot/dérivé, horloge, disponibilités et empreintes. Ne pas redistribuer les cours.

| Source repérée | Statut | Usage |
|---|---|---|
| [btc-historical-data](https://github.com/goldaj/btc-historical-data) | Release privée vérifiée, Bitstamp BTC/USD M1/H1/D1 ; pré-Bitstamp 2010–11 seulement indicatif D1. | Référence et provenance, pas d'heures indépendantes en doublonnant les copies ; pas de mélange du pré-Bitstamp pour fabriquer des OHLC. |
| [market-data-library](https://github.com/goldaj/market-data-library/blob/main/docs/status.md) | BTC/USD canonique Bitstamp, avec extension officielle du même marché en 2026. ETH Bitfinex/Bitstamp/Gemini est un autre instrument ; les backfills Binance SOL/ZEC/HYPE ne sont pas BTC/USD. | Le corpus canonique n'est pas une deuxième bourse de BTC/USD ; les portions 2022–26 restent fermées dans cette recherche. |
| [TRAME, archive Binance](../dossier/recherche_lcm/sources_reelles/manifest_exemple.json) | Un manifeste et une empreinte immuable pour l'archive officielle Spot BTC/USDT H1 mars 2020, pas l'intégralité des CSV. | Récupération publique pré-2022 et vérification de l'échantillon épinglé, [protocole XV02](../s3r_exotic/PROTOCOL_XV02_BINANCE_FULL.md). Devise de cotation USDT, pas USD ni perpétuel. |
| [Anciennes expérimentations bourse](https://github.com/goldaj/entrainement-ia-prediction-bourse-experiments) | Récupérateurs Binance et CryptoCompare versionnés, pas de release de données ni d'historique complet trouvé dans la branche par défaut. | Ne pas qualifier une source à partir du seul récupérateur ; CryptoCompare peut agréger plusieurs échanges, à identifier avant usage. |
| [Hyperliquid BTC pilot](https://github.com/goldaj/hyperliquid-btc-pilot) | Contrat pointant sur Bitstamp BTC/USD ; le code du bot n'est ni une archive de cotation indépendante, ni utilisé dans ce travail. | Ne pas confondre historique spot et exécutions. |
| [Coinbase Exchange XV01](../../results/experiments/20261206_s3r_exotic_crossvenue/REPORT.md) | Nouvelle capture privée BTC/USD H1 : 5 semaines et 830 heures appariées, 92,41 % de signes identiques à Bitstamp. | Diagnostic utile mais sous-dimensionné pour attribuer l'écart de clôture. |

Pour accroître le contexte, priorité à une jointure exacte par **fin de bougie UTC** et à une comparaison « mêmes dates et même modèle » avant toute supervision multisource. Utiliser une nouvelle série comme variable explicative disponible à l'origine, ou comme réplique distincte, pas en répétant mécaniquement la même heure dans l'échantillon de validation. Une comparaison entre bourses ne remplace jamais une période indépendante.

## Mise à jour D1-73 : Bitstamp BTC/EUR

L'[API officielle Bitstamp](https://www.bitstamp.net/api/) a fourni six captures annuelles D1 pré-2022 (2016–21), 275 634 octets, 2 081 bougies valides et 1 826 jours complets appariés à BTC/USD sur 2017–21. Prix positifs, volumes non nuls, UTC, bornes et hachages vérifiés, pas de rapprochement à une autre date ni de redistribution. Marchés spot de deux devises, sur une même plateforme ; n'est pas une validation indépendante. [Rapport EUROVIEW et manifeste des captures](../../results/experiments/20261206_s3r_d1_euroview/REPORT.md).

## Mise à jour D1-80 : taux du perpétuel Binance BTCUSDT

[Série historique USDⓈ-M et protocole](../../results/experiments/20261206_s3r_d1_funding/REPORT.md) : dérivé, séparé du spot. Vingt-quatre archives janv. 2020–déc. 2021 validées, 2 193 règlements et 731 jours complets. Trois mois 2019 demandés renvoient 404. Capture et valeurs hors dépôt, manifeste par mois dans le rapport. Pas de prise de position ou de frais payés.

## Contexte externe distinct : Cboe VIX

La [source primaire Cboe](https://www.cboe.com/tradable-products/vix/vix-historical-data) fournit 1 763 clôtures quotidiennes archivées du 2 janvier 2015 au 31 décembre 2021. Collecte [bornée](../../research/s3r_exotic/vix_source.py), cache filtré privé SHA-256 `89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679`. Disponible à D+3 UTC dans les essais ; approximation conservatrice, pas de suivi point-en-temps de révisions. Ceci n'est ni une cotation BTC ni un dérivé BTC. Le VIX ne bat pas le modèle de direction en [H1-172](../../results/experiments/20261206_s3r_exotic_fearlag/REPORT.md) ni en [D1-98](../../results/experiments/20261206_s3r_d1_fearlag/REPORT.md). Aucun détail de prix redistribué.

## Contexte relatif spot : Bitstamp ETH/BTC

L'[API OHLC primaire](https://www.bitstamp.net/api/) a retourné 1 599 cotations D1 valides sur 2016–21 (aucune en 2016, 138 en 2017, 2018–21 complets). Six archives bornées sous cache privé, empreintes et requêtes dans [les agrégats D1-101](../../results/experiments/20261206_s3r_d1_ethlead/metrics.json). Cette paire a le BTC comme devise de cotation ; ce n'est pas un substitut à BTC/USD ni un historique calculé en divisant des prix d'autres lieux. Lag minimum 24 h, pas de gain dans les [pilotes D1](../../results/experiments/20261206_s3r_d1_ethlead/REPORT.md) et [H1](../../results/experiments/20261206_s3r_exotic_ethlead/REPORT.md). Aucun détail de prix redistribué.

## ETH/BTC Binance H1 (7 décembre, complément distinct)

[ETHPHASE H1-190](../../results/experiments/20261207_s3r_exotic_ethphase/REPORT.md) : 24 mois spot horaires 2020–21, 17 507 clôtures valides, 6 incomplètes, 1 invalide, aucun doublon. Couple ETH/BTC direct, pas ETH/USD implicitement normalisé, et pas de duplication des cibles BTC/USD. Empreintes figées avant ajustement dans [ethphase_pins.json](../s3r_exotic/ethphase_pins.json) ; le cache de données brutes reste privé.
