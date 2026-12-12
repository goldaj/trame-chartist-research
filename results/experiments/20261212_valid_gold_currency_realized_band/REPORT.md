# VALID — Conversion réelle : trois inversions ponctuelles, aucune robuste

[Protocole](PROTOCOL.md) 23e79f3. BTC/USD, PAXG/USDT et USDT/USD : 72 clôtures communes entre le 13 et le 16 décembre 2021, 71 variations adjacentes, aucun trou. Les 70 heures de l'audit précédent exigeaient en plus USDC/USD, absent du présent protocole. Empreinte de la [bougie Bitstamp](https://www.bitstamp.net/api/) USDT/USD `6f79005b9ad6579f4f5aad9806047176f4331979e866449ab46bac88e206ba60`, [Binance Vision](https://github.com/binance/binance-public-data/blob/master/README.md) PAXG décembre `ef793b66b2ec4b1571295d10842783db186714f3366b4d9b42595930bd288106`; BTC vérifié dans le script.

- Corriger avec la clôture USDT/USD inverse **3/71** signes (4,23 %) face au quotient brut.
- Sous les extrêmes réalisés des deux heures, **62/71** signes sont déterminés ; aucun ne contredit le quotient brut. Les trois inversions font partie des neuf cas où l'intervalle ne fixe pas le signe, tous dotés d'un signe ponctuel.
- Ce résultat ne prouve ni disponibilité à la microseconde, ni meilleure direction BTC, ni prix exécutable. Les extrêmes de bougies ne sont pas un carnet.

Rejouer depuis la racine des archives BTC, présent code et `grammar_check.py` de la [fixture](../20261212_gram_gold_currency_interval/check.py), archives historiques aux chemins indiqués. Pas de publication de cours ni de prédiction. Agrégats Binance, recherche non commerciale [CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Réserve fermée.
