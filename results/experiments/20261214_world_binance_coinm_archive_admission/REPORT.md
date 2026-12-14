# WORLD — la voie COIN-M reste une candidate, pas une source admise

La [documentation Binance](https://github.com/binance/binance-public-data) décrit un historique COIN-M distinct des séries spot et USD-M. Test borné d'un [fichier de contrôle BTCUSD_PERP au 1er septembre 2020](https://data.binance.vision/data/futures/cm/daily/aggTrades/BTCUSD_PERP/BTCUSD_PERP-aggTrades-2020-09-01.zip.CHECKSUM) : **aucune réponse HTTP exploitable au seul essai**. Cela n'atteste ni une erreur 404, ni l'existence de ce fichier précis. Sans empreinte, le ZIP n'a pas été demandé. Zéro ligne relue, aucune capacité d'archive établie.

Ne pas substituer un équivalent spot ou USDT sous le même identifiant : devise de collatéral, unité de contrat, et rôle du champ de côté devront être vérifiés. À défaut d'une archive ciblée accessible sans frais et d'horloges utilisables, les travaux passent aux jeux déjà qualifiés ou à une autre famille de sources. Pas de nouvelle tentative dans ce protocole et aucun score.

Reproduction : `python world_binance_coinm_archive_admission.py <sortie privée>` (checksum requis avant téléchargement ZIP ; protocole et caps fixés).
