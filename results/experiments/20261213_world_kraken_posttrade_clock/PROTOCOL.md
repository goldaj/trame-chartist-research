# WORLD · Kraken PostTrade sépare-t-il les horloges avant 2022 ?

[API publique PostTrade](https://docs.kraken.com/api/docs/rest-api/get-post-trade) : `trade_ts` est le matching, `publication_ts` la publication par le fournisseur, ni l'un ni l'autre n'est la réception du client. Vérifier si le format existe réellement en 2021 sur BTC/USD. Une requête anonyme bornée au 1er juillet 2021, 00:00–00:10 UTC, 20 lignes, 12 s au plus, ≤256 KiB. Aucun appel de compte ni nouvelle tentative identique. Un résultat vide ou une erreur ne prouve pas l'absence de transactions pendant cette période.

Vérifier code HTTP, schéma, fuseaux source, événement dans la fenêtre ; calculer seulement le nombre de cas et les écarts entre horloges si les deux champs existent et sont représentatifs. Pas de tarifs ni ordres ni réserve, ne pas publier de prix ni de données par cas. Cette source est une vérification d'horloge d'exécution, pas un carnet de cotations.
