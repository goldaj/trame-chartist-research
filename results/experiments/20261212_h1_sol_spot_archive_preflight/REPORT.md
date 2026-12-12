# H+1 : SOL est catalogué, aucun lot n’a passé la qualification réseau

[Protocole](PROTOCOL.md) · [Code](check.py) · [États](METRICS.json). Les quatre vérifications ZIP + checksum du spot Binance SOL/USDT finissent en **URLError**. Aucun mois ne franchit le contrôle ; la sonde ne distingue pas un échec d’archive d’un échec de checksum. Ce n’est ni un 404 ni une preuve que les données historiques n’existent pas. La bibliothèque consultée référence le spot, pas le perpétuel natif Hyperliquid.

Ne pas tester le signal sur ce lot ni le remplacer par une série moderne. Si un export pré-2022 déjà archivé devient accessible en lecture seule, contrôler sa provenance, son empreinte et son horloge avant tout contraste SOL frais/retardé. Ne pas répéter ces quatre requêtes à l’identique. [Archives et conditions Binance](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours, score, action de marché ou accès à la réserve.
