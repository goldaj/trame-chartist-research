# WORLD — la conversion USDT/USD ne fait pas disparaître le désaccord extrême

Pour l’heure historique sélectionnée par le [contrôle de queue](../20261215_valid_h1_venue_tail_check/REPORT.md), la jambe indépendante USDT/USD de Bitfinex est disponible aux deux extrémités, en minute et en heure, avec volume positif et le même rendement. Ce prix ne passe pas par le BTC. Les variations sont logarithmiques, en points de base :

- Bitstamp BTC/USD : **−490,99 pb** ; Binance BTC/USDT : **+86,26 pb**.
- USDT/USD Bitfinex : **−25,92 pb** ; Binance ramené en USD avec ce pont : **+60,34 pb**.
- Écart résiduel au Bitstamp : **551,33 pb** au lieu de **577,25 pb**. Le pont réduit l’écart d’environ **4,5 %**, sans changer le sens de Binance.

Sur cet exemple, le numéraire direct testé ne suffit donc pas. On ne peut pas attribuer le reliquat à une cause précise (lieu d’exécution, segmentation des trades, liquidité ou données), ni généraliser la taille des écarts. La conversion utilise une cotation d’une troisième place, pas un prix exécutable agrégé. Garder les places distinctes dans TRAME et ne pas traiter le rendement BTC/USDT comme BTC/USD sans vérifier le pont ; cela n’implique pas que changer le label explique le plafond.

[Documentation Bitfinex](https://docs.bitfinex.com/reference/rest-public-candles), [protocole](PROTOCOL.md), [variations et empreintes](metrics.json), [lecteur H1](../20261215_h1_cross_venue_close_shape/check.py), [sélection du cas VALID](../20261215_valid_h1_venue_tail_check/check.py). Rejeu : `python check.py <cache> <sorties CUT> <lecteur H1> <cache du pont> <lecteur VALID>`. Aucun prix brut, horodatage individuel, fit ni réserve.
