# GRAM — Un rythme sans point de départ perd une partie du message
Sur **4 096 phrases synthétiques**, l’étiquette décrit le changement de rythme entre le début et la fin. Les quatre codes ne changent pas si le tempo est multiplié par trois ; leur capacité à conserver la phase, en revanche, diffère.

| Code | Codes distincts | Codes jamais répétés | Formes avec ambiguïté d'étiquette |
|---|---:|---:|---:|
| Durées triées | 56 | 0 | 4 092 |
| Rotation circulaire | 570 | 0 | 4 092 |
| Rotation avec deux ancres début/fin | 2 052 | 766 | 2 276 |
| Mot ordonné, invariant au tempo | 3 367 | 2 702 | 0 |

Par exemple, `[1,1,1,1,2,1]` et `[1,1,2,1,1,1]` ont le même code de rotation **même avec les deux ancres** : le seul intervalle long n'est pourtant pas dans la même moitié. Le code ordonné sépare tous les cas de la fixture, mais **80,25 % de ses codes ne se répètent qu'une fois**. La réussite du décodage rétrospectif n’offre donc aucune garantie d'apprentissage du prochain événement. Suite utile : conserver la différence de phase par un petit alphabet de positions plutôt que conserver intégralement chaque phrase. Aucun score de BTC, ni réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Décomptes](results.json).
