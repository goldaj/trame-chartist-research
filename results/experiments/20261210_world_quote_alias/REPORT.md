# WORLD · Le bloc ETH/BTC mesure surtout un mouvement relatif, pas ETH seul
Sur **5 737 transitions communes** du banc WORLDHOUR (10 716 TRAIN), le signe horaire ETH/BTC négocié est le même que celui d’ETH/USDT − BTC/USDT, en log, **98,64 %** du temps (5 659). Il n’est identique au signe ETH/USDT seul que **71,68 %** du temps (4 112). La comparaison varie volontairement l’unité de cotation ; elle ne traite pas la différence entre le dollar et l’USDT comme un rendement.

| Contexte | Bits par prochain mot BTC (moins = mieux) | Mots exacts |
|---|---:|---:|
| BTC seul | 2,55269 | 1 612 |
| + ETH/BTC | 2,55366 | 1 612 |
| + ETH/USDT | 2,55623 | 1 602 |
| + ETH/BTC synthétique | 2,55319 | 1 604 |
| + BTC/USDT | 2,55262 | 1 611 |
| + ETH/USDT retardé de 24 h | 2,55420 | 1 596 |

Aucune amélioration établie, les intervalles appariés de chaque écart contiennent zéro. Le choix du numéraire change sensiblement le **sens du champ**, même quand il ne change pas la qualité du décodage. Il vaut mieux conserver explicitement la devise du numérateur et celle du dénominateur, sans considérer les deux versions de l’ETH comme des observations indépendantes. Cette conclusion est limitée à un signe horaire et au décodeur fréquentiel du mot BTC ; elle ne porte ni sur le token entier, ni sur la direction BTC, ni sur d'autres horizons ou champs.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_quote_alias.py) · [Agrégats et SHA des clôtures](metrics.json). Deux exécutions identiques octet pour octet. Sources de [TRIANGLEECHO](../20261209_s3r_exotic_triangleecho/REPORT.md) et horloge de [WORLDHOUR](../20261209_s3r_exotic_worldhour/REPORT.md). Rejouer depuis le dépôt préparé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/trame_parallel/world_quote_alias.py`.
