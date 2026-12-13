# H+1 · Exécutions XBTUSD : appariement non réalisable sur ce lot

À la [route d’archive publique BitMEX](https://public.bitmex.com/data/trade/), la demande du seul préfixe 512 Kio du 1er juillet 2021 a expiré après **12 secondes** : code curl 28, aucune réponse HTTP, aucun octet reçu. Le contrôle [Tardis](https://docs.tardis.dev/api/http-api-reference) n'a pas été demandé, conformément à la garde d'appariement. **Aucune observation, horloge vérifiée, couverture ou prévision.** Cela ne prouve ni l’absence ni une interdiction de la donnée sur la plate-forme.

Ce volet vise les exécutions, non les cotations déjà qualifiées sur [deux blocs de carnet](../20261212_h1_bitmex_quote_lot_pair/REPORT.md). Les tailles exécutées ne remplacent pas des quantités en attente. Prochaine piste admissible : une archive d’exécutions pré-2022 déjà disponible au dépôt avec droits vérifiés, et une capture de réception distincte ; sans cela ne pas lancer de fit ni rejouer le même appel. Aucun accès de compte, coût, ordre ou réserve.

[Protocole](PROTOCOL.md) · [Code](probe.py).
