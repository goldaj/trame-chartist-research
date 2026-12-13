# H+1 · Une alternative REST au fichier quotidien BitMEX

Les accès répétés à l'archive gzip et le rejeu WebSocket Tardis n'ont pas répondu. Cette fois, interroger seulement l'[API publique native documentée](https://github.com/BitMEX/api-connectors/blob/master/swagger.json) `GET /api/v1/quote`, XBTUSD, le 8 novembre 2016 de 11:55 à 12:05 UTC, compte maximum 100, une requête, 12 s au plus. Sinon noter précisément le statut et ne pas répéter à l'aveugle. Pas de clé, frais, ordre ni réserve.

Si succès : valider symbole, champs, intervalle, positivité et non-croisement ; distinguer doublon exact et même horodatage à état différent. Si 100 lignes, support possiblement tronqué. Horloge événement seulement : aucun timestamp de réception ne peut être déduit de l'heure de lecture REST actuelle. Ne pas publier de prix bruts, aucun fit, aucun score.
