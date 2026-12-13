# GRAM : la seconde lève peu d’ambiguïtés entre deux flux d’exécution

[Protocole](PROTOCOL.md) · [Code](check.py) · [Contrôle de l’archive](../20261213_h1_trades_guard_replicate/DAY_08.md). Rejouer : `python check.py BTCUSDT-trades-2021-11-08.zip`. Empreinte officielle, fixture d’alternance, horloge et continuité des ID, emboîtement des ensembles possibles vérifiés.

Les trois premières variations non nulles de prix côté acheteur et côté vendeur sont présentes dans les **1 440 minutes** de la journée (2 349 581 exécutions lues). La reconstruction garde les mêmes événements et ne change que la résolution de l’ordre inter-côtés. Même en cas d’égalité, l’ordre local des lignes reste une hypothèse conditionnelle au format archive.

| Horodatage d’exécution | Minutes avec plusieurs comptes possibles |
|---|---:|
| Minute | 887/1 440 (61,60 %) |
| Seconde | 780/1 440 (54,17 %) |
| Milliseconde | 9/1 440 (0,63 %) |

Au passage minute → seconde, l’ensemble des comptes se rétrécit dans 405 minutes, pas toujours jusqu’à un seul compte ; au passage seconde → milliseconde, il se rétrécit dans 776. Deux ordres groupés arbitraires auraient masqué 316 des 887 ambiguïtés de la minute. Pour ce token et ce jour, demander une datation plus fine que la seconde si l’on veut le compte exact ; un intervalle reste préférable à un bris d’égalité inventé. C’est une qualification **conditionnelle aux timestamps d’exécution**, pas une preuve de l’ordre reçu par un observateur, de l’indépendance des deux côtés ou du signal BTC. Aucun fit ni score.
