# Volume exécuté : archive trouvée, acquisition incomplète

[Protocole avant acquisition](PROTOCOL.md) · [format officiel](https://github.com/binance/binance-public-data#spot). [Archive Binance spot BTCUSDT de transactions](https://data.binance.vision/data/spot/daily/trades/BTCUSDT/BTCUSDT-trades-2021-11-15.zip), journée 15 novembre 2021 UTC. [Somme publiée](https://data.binance.vision/data/spot/daily/trades/BTCUSDT/BTCUSDT-trades-2021-11-15.zip.CHECKSUM) : `5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455`.

Le téléchargement borné (`curl -fSs --max-time 12 --max-filesize 33554432`) s’est arrêté après **1 367 084 / 19 484 535 octets (7,02 %)** ; sortie 28, pas d'échec de checksum puisque le fichier intégral est absent. Le préfixe local est conservé mais ni décompressé ni utilisé en analyse. L'archive M1 du même mois est en cache. Pas encore de conclusion sur les bandes de volume, les trous du flux ou la synchronisation.

Suite possible dans un nouveau cycle : vérifier le support des plages HTTP sur cette archive publique et reprendre uniquement des segments `206 Content-Range` cohérents, dans un budget borné et avec somme de l'archive intégrale avant lecture. Si les plages ne sont pas supportées, ne pas traiter le préfixe comme une journée ; changer de source ou lot. Aucun modèle et aucune réserve.
