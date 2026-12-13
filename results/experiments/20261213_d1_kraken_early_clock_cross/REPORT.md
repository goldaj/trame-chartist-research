# J+1 · Kraken : l’heure n’explique pas à elle seule la différence d’archive

[Protocole avant appels](https://github.com/goldaj/trame-chartist-research/commit/92de4234c05a55c6181cfb2bf82d24230d8ef025) · [Code](check.py). [API publique des événements d’ordres](https://docs.kraken.com/api-reference/market-history/get-public-order-events), inverse PI_XBTUSD, une seconde le 1er juillet aux mêmes heures UTC.

| Année | 00:00:00 | 23:55:00 |
|---|---:|---:|
| 2019 | Délai réseau 12 s, réponse inconnue | 0 événement servi |
| 2020 | 0 événement servi | 0 événement servi |
| 2021 | 153 événements distincts | **272 événements distincts** |

La mesure 2021 à minuit est [celle du volet H+1](../20261213_h1_kraken_one_second_order_slice/REPORT.md), celles de 2019/2020 à 23:55 sont [les sondes antérieures](../20261213_d1_kraken_early_clock_support/REPORT.md) ; elles n’ont pas été répétées. Dans la nouvelle seconde 2021, 170 millisecondes distinctes, 71 placements, 119 mises à jour, 81 annulations et un rejet, sans token de continuation. Les 272 événements ne sont ni des transactions exécutées ni une mesure de volume.

**Décision :** à ces deux heures, 2021 est servi et 2020 ne l’est pas. Le choix de l’heure ne suffit donc pas à expliquer le contraste observé. Deux secondes vides ne datent pas le début de l’archive, et le délai 2019 est inconnu, non nul. Avant un backtest, privilégier une route historique dont la couverture est documentée ou quelques dates réparties plutôt que balayer toutes les secondes. Pas de preuve de couverture d’un jour entier, pas de fit, pas de prix ni événements bruts exportés, réserve fermée.
