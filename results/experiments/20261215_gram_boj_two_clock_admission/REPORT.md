# GRAM · Le taux Tokyo de 09 h n'est pas le bulletin connu à 09 h

La [Banque du Japon](https://www.boj.or.jp/statistics/market/forex/fxdaily/index.htm) indique publier le bulletin quotidien après la fin des heures ouvrables. Comme il contient la mesure de 17 h JST, **08 h UTC est une borne inférieure** pour ce bulletin, pas une heure de réception mesurée. La mesure de 09 h JST correspond à 00 h UTC, pas à une publication à minuit. L’extrait [FM08](../20261215_world_boj_usdjpy_two_clocks/PROTOCOL.md) ne contient que les dates observées et un horodatage de mise à jour de la série, pas le premier reçu historique. Une cotation obtenue directement sur le marché serait une autre source et n’est pas évaluée ici.

| Comparaison de dernière date disponible | H+1 (43 800 origines) | J+1 (1 826 origines) |
|---|---:|---:|
| 00 h UTC naïf contre borne basse de 08 h | 9 768 | 1 221 |
| Borne basse de 08 h contre règle conservatrice J+2 UTC | 33 669 | 1 221 |
| Naïf 00 h contre règle J+2 UTC | 35 853 | 1 494 |

Le premier écart de 9 768 heures correspond à **1 221** dates distinctes de cotation ; ce ne sont pas autant d'annonces indépendantes. La règle J+2 UTC (deux minuits depuis le jour observé) n’atteste pas par elle-même la réception : elle retarde la jointure d’une archive rétrospective. À défaut de millésimes d’origine, il faut lui adjoindre un témoin âge/disponibilité et ne jamais revendiquer une réaction intrajournalière à un horaire seulement nominal. Les calculs comparent des **états disponibles**, sans lire les labels, sans entraîner ni évaluer de prévision, sans publication de séries ni accès à la réserve.
