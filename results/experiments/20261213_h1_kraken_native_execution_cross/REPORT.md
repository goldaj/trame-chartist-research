# H+1 · Un flux d’ordres actif n’est pas un flux d’exécutions

[Protocole avant appels](https://github.com/goldaj/trame-chartist-research/commit/8d6a9f0fc51d0603019ea66b0af5c7b15ba4697f) · [Code](check.py). Deux requêtes bornées à la [route publique d’exécutions Kraken](https://docs.kraken.com/api-reference/market-history/get-public-execution-events), même inverse PI_XBTUSD, même seconde UTC du 1er juillet 2021 que les diagnostics [ordre 00:00](../20261213_h1_kraken_one_second_order_slice/REPORT.md) et [ordre 23:55](../20261213_d1_kraken_early_clock_cross/REPORT.md).

| Début UTC | Événements d’ordres distincts servis | Exécutions servies | HTTP / suite |
|---|---:|---:|---|
| 00:00:00 | 153 | 0 | 200 / non |
| 23:55:00 | 272 | 0 | 200 / non |

La présence de centaines d’événements d’ordres ne valide **aucun volume signé exécuté**. Les deux secondes vides ne permettent ni de distinguer activité réelle et couverture de la route, ni de vérifier les champs taker/maker ou la différence d’horloge wrapper/exécution. Leur contrôle ne doit pas être noté comme réussi sur zéro ligne. La bonne suite est une fenêtre bornée autour d’un trade confirmé indépendamment sur **le même dérivé** ; Kraken Spot n’est pas ce témoin. En attendant, conserver distincts les agrégats d’ordres et les transactions, avec état « source non qualifiée » plutôt que volume zéro. Aucun fit, prix, ordre ou réserve.
