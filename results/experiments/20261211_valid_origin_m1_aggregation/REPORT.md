# VALID — Une minute future ne doit jamais entrer dans l’heure précédente

**68 fenêtres** appariées passent le rejeu sans effet d’une sentinelle postérieure à l’origine et toutes refusent un trou. Dans le témoin volontairement incorrect, ranger les bougies sur leur heure d’ouverture au lieu de leur fin révèle la sentinelle dans **17 cas** en utilisant une barre à l’origine exacte. Cela valide une règle de positionnement, pas la latence réelle des historiques. Sur le prochain fit, la fenêtre avec tampon deux minutes et l’entrée exactement à l’origine restent des bras séparés ; la cible est identique.

La référence [WICKCHOIR](../../../research/token_grammar/wickchoir.py) emploie la clôture t pour le label et o=t−1 h pour l’origine ; l’essai récent [H1-1249](../20261211_s3r_exotic_hidden_within_block_area_m1/REPORT.md) arrêtait plutôt ses entrées à o−2 h. Comparer les deux sans déplacer le label. Aucun gain BTC ici.

[Protocole](PROTOCOL.md) · [Métriques](METRICS.json) · [Code](../../../research/trame_parallel/valid_origin_m1_aggregation.js).
