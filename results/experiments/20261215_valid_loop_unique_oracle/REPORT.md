# VALID — Les corrections propres à la première boucle ne dépassent pas le hasard apparié

Rejeu des parents H+1 et J+1, sans changer l’ajustement avant 2021. Le menu témoin contient somme des signes, aire terminale et premier franchissement avec flux retardé. Le résultat ci-dessous ajoute le premier franchissement avec le flux réel à un oracle qui connaît déjà la direction.

| Lot | Bascule distincte | Réparations uniques | Gain oracle (pts) | P95 du hasard apparié (pts) |
|---|---:|---:|---:|---:|
| H+1 S1 | 23 | 11 | +0,255 | +0,368 |
| H+1 S2 | 25 | 9 | +0,204 | +0,362 |
| J+1 S1 | 8 | 2 | +1,087 | +2,342 |
| J+1 S2 | 12 | 3 | +1,650 | +3,897 |

Aucun des quatre gains ne dépasse le témoin, y compris les deux lots J+1 où le petit menu dépasse 77 % avec les réponses. Les 4 096 tirages conservent les nombres de désaccords par mois, par sens et quartile de marge natifs, ainsi que l’exposition aux désaccords des trois témoins. Le seuil de poids de classe correspond à la même cohorte complète ; le hasard ne peut agir que sur le même support disponible. Le rang supérieur va de 58 à 98 % avant correction des quatre contrastes. C’est un diagnostic de diversité, **pas** une observation de performance prédictive, et il ne remet pas en cause les différences structurelles du token.

Rejeu un fil sous verrou VALID : `PYTHONPATH=. python check.py parent_H1.py parent_D1.py base.py feed.py dossier_ETHBTC`. [H+1](../20261215_h1_oriented_btc_eth_flow_prefix/check.py) · [J+1](../20261215_d1_oriented_btc_eth_flow_prefix/check.py) · [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
