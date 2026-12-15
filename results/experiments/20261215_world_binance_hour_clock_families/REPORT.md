# WORLD — Les clôtures irrégulières de Binance sont partagées entre plusieurs paires

Sur **8 760 heures** de 2021 dans les quatre archives complètes (ETH/BTC, BTC/USDT, PAXG/USDT et USDC/USDT), **13 heures manquent aux quatre**, et les quatre heures irrégulières touchent au moins trois paires. Lorsque la cinquième archive, ETH/USDT, est disponible (11 mois, 8 016 heures), elle reproduit les irrégularités des quatre mêmes heures. Les **59 fichiers** correspondent à leurs checksums.

- Dans **un cas**, les cinq paires ont exactement le même décalage : clôture encodée 3 599 000 ms après l’ouverture, au lieu de 3 599 999.
- Dans **trois autres**, les heures d’ouverture sont communes mais les clôtures diffèrent entre paires ; USDC/USDT est normal et actif à l’un des trois repères.
- Aucun zéro de volume sur les heures normalement clôturées du panel commun. Une absence n’est donc pas un zéro.

Cette coïncidence montre qu’il faut porter un identifiant de source collective et un masque propre à chaque paire : quatre flux Binance ne font pas quatre confirmations indépendantes à ces repères. L’archive seule n’établit ni la cause de l’anomalie, ni une interruption des échanges, ni ce qu’un agent aurait reçu à l’époque. Ne pas rectifier les heures ou les recopier entre paires sans preuve indépendante ; garder le repli déjà testé. Aucun score de marché ; juillet ETH/USDT absent du cache contrôlé, pas affirmé absent de Binance. [Schéma officiel](https://github.com/binance/binance-public-data#klines) · [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
