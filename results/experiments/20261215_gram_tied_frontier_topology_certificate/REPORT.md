# GRAM — Une heure commune n’empêche pas toujours de certifier le chevauchement

Sur **784** paires d’épisodes synthétiques, **364** partagent au moins une heure de frontière. Le type exact (disjoint, imbriqué, croisé) ne peut pas être certifié pour ces 364 paires. Mais **252/364 (69,23 %)** ont un **chevauchement de durée positive garanti** ; seules 112 restent ambiguës sur ce point. On peut donc extraire une information utile sans prétendre reconstituer l’ordre précis.

Exemples : deux épisodes qui commencent dans la même heure et expirent dans des heures ultérieures se chevauchent forcément. Si l’un se termine dans l’heure où l’autre commence, on ne sait pas s’ils se chevauchent, se touchent ou sont disjoints. Un ordre arbitraire par nom du canal peut être contredit par un autre ordre strict admissible dans les **364** cas d’heure partagée.

Vérifié par **200 704** raffinements des frontières, y compris les égalités exactes. Critère frugal de chevauchement certain : la première heure de fin est strictement après la dernière heure de début. Il ne faut rien certifier avant de disposer des deux fins. Cela prépare un nouveau bras binaire à données horaires identiques pour le pilote J+1, sans commander d’emblée un historique plus fin. Pas de score marché. Rejeu : `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
