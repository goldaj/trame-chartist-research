# H+1 · Décomposer la divergence de signe BTC entre places sans appeler USDC un dollar

Sur Bitstamp BTC/USD M1 agrégé à la clôture H1 (2021), Binance BTC/USDT H1 et USDC/USDT H1 natifs, regarder à l'origine t les **rendements de clôture à clôture** déjà terminés de t−1h à t. Former le BTC/USDC synthétique par soustraction log du rendement USDC/USDT au rendement BTC/USDT. Éliminer bougies Binance avec champ de clôture non conforme (sans décaler), heures Bitstamp incomplètes, et fenêtres dont une série manque à un des deux bords. Même support pour les trois bras : nominal BTC/USDT, synthétique en USDC, synthétique avec variation de la paire stable **retardée d'une heure** (exige aussi t−2h). USDC n'est pas assimilé à USD ; le contraste mesure uniquement l'effet du numéraire proxy et peut aussi contenir un écart de place. Aucune hypothèse de délai de réception égale.

Décompter signes +/−/0 du rendement, franchissements qui résolvent ou ajoutent un désaccord face à Bitstamp BTC/USD, support et recouvrement entre changement réel et retardé. Sans ajustement, calculer plafond idéal des seules corrections CUT permises aux heures où la conversion change une direction, sur toutes les 8 760 cibles H+1 2021, origine t=cible−1 h. Comparatif de couverture et d'attribution seulement, pas de signal directionnel confirmé. Empreintes Bitstamp 2021, CUT et 24 archives officielles vérifiées ; aucun fit, prix ni cas individuel publié, réserve 2022–26 fermée, une passe CPU ≤60 s.

Archives Binance H1 :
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
- `USDCUSDT-1h-2021-01.zip` : `0107689c75de1654e8033bd10865d503f20c5d98aeb59e7bf730726f9b8bf7b5`
- `USDCUSDT-1h-2021-02.zip` : `79c42177cf9c5bc8bba7bfc5a03eec60683a0f4d2df22438f24dcf89aa2c8491`
- `USDCUSDT-1h-2021-03.zip` : `93dade67b43a00b421bbfdc3d7e88ade11f0018622fea708e56b994709d24d4a`
- `USDCUSDT-1h-2021-04.zip` : `90319fcb29e82e7b1ee1723e4f866fd2aab929c422165cec1246893beb59e099`
- `USDCUSDT-1h-2021-05.zip` : `12a38c95fcfc1a22904d9dd6ae85b446ac94409cd116c136c30016062f3dd159`
- `USDCUSDT-1h-2021-06.zip` : `9b812b8ff0faf3b62e22f3c457ad3ef3eda52941e783230b8ddeef5b8842c934`
- `USDCUSDT-1h-2021-07.zip` : `7e8d9dedbe366a89948514f376227d51e4261dfc89af50407ddbdb9eeca4ac2b`
- `USDCUSDT-1h-2021-08.zip` : `aa6cde12ecfdc5d7fcd9f552c9c6d75df10f19ced969b47844fd9dc7babd3842`
- `USDCUSDT-1h-2021-09.zip` : `69d44bed4f81740b10c625ed2423d22839c2aaefed2a98d53f78d4369ebdff85`
- `USDCUSDT-1h-2021-10.zip` : `76c76a3ffefc0f1b6f12b0fc96ef418819cdfbd0a41552d7fb2cc399971a2493`
- `USDCUSDT-1h-2021-11.zip` : `78fc31103a239a805e12131428cc4f1d48eb0bd4e0478908487c4bb0d7eb3ff0`
- `USDCUSDT-1h-2021-12.zip` : `01a9f538cddc63f43b75dd196cdfc6890bc4380daa3c88fd943b58b607ead167`
