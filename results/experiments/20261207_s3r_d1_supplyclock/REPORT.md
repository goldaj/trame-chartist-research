# D1-278 SUPPLYCLOCK — la date ne prouve pas la disponibilité

[Protocole](../../../research/s3r_d1/PROTOCOL_278_SUPPLYCLOCK.md) · [Code](../../../research/s3r_d1/supplyclock_d1_278.py) · [Mesures](metrics.json)

[Documentation de disponibilité Coin Metrics](https://docs.coinmetrics.io/network-data/network-data-overview/availability). Une réponse de 212 246 octets donne 1 094/1 094 temps d’achèvement par actif, sous forme de chaînes d’époque Unix. Sur le millésime actuel, **les 1 094 achèvements USDC sont après 2021**. On ne peut pas faire passer ce millésime pour une observation disponible à l’époque ; cela ne prouve pas qu’aucune version antérieure n’existait. USDT-ETH : 258 achèvements au plus 24 h après la fin nominale, 283 sous 48 h. De nombreux horodatages reflètent une livraison bien plus tardive.

Un achèvement d’ensemble n’est ni le premier horodatage de publication de SplyCur ni un historique de ses révisions. Ne pas entraîner le duo sur une jointure à la date ou sur un simple décalage d’un jour. Identifier une preuve par millésime ou reconstruire un sous-corpus on-chain borné avant un test causal. Deux relectures identiques. Aucun fit, prix cible, nouvelle période ou réserve ouverte.

Rejouer au cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.supplyclock_d1_278 --out out/d1-278`.
