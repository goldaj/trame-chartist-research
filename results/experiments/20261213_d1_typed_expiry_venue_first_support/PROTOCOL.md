# J+1 · Délais typés avec 24 clôtures horaires

Reprendre la [règle du premier support H+1](../20261213_h1_typed_expiry_venue_first_support/REPORT.md), cette fois sur 24 bougies H1 entièrement closes à chaque origine de prévision J+1 (cible minuit UTC −24h), cibles 2020–21, repère TWIN. Bitstamp M1 agrégé par 60 minutes présentes, trois années 2019–21 épinglées ; Binance BTCUSDT H1 natif : décembre 2019 et mois 2020–21, empreintes officielles ci-dessous. Précontrôle UTC à trois fixtures. Témoin à place unique Bitstamp contre lui-même retardé de 1h, à support commun. Garder absences au repère. BTC/USD et BTC/USDT distincts, latence réelle non établie.

Impulsion H1 open/close log à 10 pb absolus, type rapide si ≥30 pb (1 heure), lent sinon (2 heures). Premier déficit strict (même signe, distance ≤ min(types)) contre uniforme avec échéances identiques (même signe, distance ≤2). Vérifier que le graphe strict ferme au plus tard au témoin à échéances égales, utiliser le contre-exemple synthétique lent/rapide avant lecture. Comparer couverture, chevauchement avec témoin de retard, erreurs accessibles, plafond favorable sur toutes les dates 2020–21 avec repli TWIN, et par année sans sélection. Pas de nouvel ajustement, de 2022–26, de publication de données par cas, ni d'extrapolation. Un fil CPU, 60s maximum.

Archives Binance H1 figées :
- `BTCUSDT-1h-2019-12.zip` : `87267b84d9f0e64ec94799d62de6730825c6a44f154ada5ed8c2dd267df78481`
- `BTCUSDT-1h-2020-01.zip` : `4ef7fa698b6821493f4c8317bc616d48bcdf5951d32fe6e40aaa7608886e51ca`
- `BTCUSDT-1h-2020-02.zip` : `0189065a1b789825448530cb3fdddcefa45ca13b0a6bca181f358c72d3a6d5e6`
- `BTCUSDT-1h-2020-03.zip` : `cc36c481c31ef93115d96b5a7045ec2ef737e5339546d6688cb1f677526c6787`
- `BTCUSDT-1h-2020-04.zip` : `4f08d13c81cadf8d5fc7afcd0924d084d2f81c7d004323812e7508ad135f89e7`
- `BTCUSDT-1h-2020-05.zip` : `1559b30329851938a54e6782cd28dcbf34ec27a6cc82132250db9a357f4eaf5a`
- `BTCUSDT-1h-2020-06.zip` : `2ccf45a7307e09dec1fd3622d54057e7e44371bf70a8be1030687f654341799e`
- `BTCUSDT-1h-2020-07.zip` : `378b83c163c8d315075189b039b027d705c3ae225461f04c1226569a4edfcb99`
- `BTCUSDT-1h-2020-08.zip` : `3b4fbdfe798389a1317e333772f176bce711856d87e68c1b77f09631b0cf4b84`
- `BTCUSDT-1h-2020-09.zip` : `46f236c7cd38d72d4a37e80a45e357e7bec48bc89cc6a36c0c17ceb92ce8d101`
- `BTCUSDT-1h-2020-10.zip` : `72fe011922ace0851a44ffa51327d75545212a7e8179867d514a5934ce93a6e0`
- `BTCUSDT-1h-2020-11.zip` : `c3f3548fd082f0fa63d2138a5aca3b572729f6351de8a20c895a80acd3ae395b`
- `BTCUSDT-1h-2020-12.zip` : `c880c8e76e2dbcbed04bc1ddd549949a94a4314520dc1f1becbd881453aa5ede`
- `BTCUSDT-1h-2021-01.zip` : `a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e`
- `BTCUSDT-1h-2021-02.zip` : `8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018`
- `BTCUSDT-1h-2021-03.zip` : `748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d`
- `BTCUSDT-1h-2021-04.zip` : `e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74`
- `BTCUSDT-1h-2021-05.zip` : `728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc`
- `BTCUSDT-1h-2021-06.zip` : `9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac`
- `BTCUSDT-1h-2021-07.zip` : `993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9`
- `BTCUSDT-1h-2021-08.zip` : `5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be`
- `BTCUSDT-1h-2021-09.zip` : `0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07`
- `BTCUSDT-1h-2021-10.zip` : `8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291`
- `BTCUSDT-1h-2021-11.zip` : `64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940`
- `BTCUSDT-1h-2021-12.zip` : `b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa`
