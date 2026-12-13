# VALID : l’alignement reste déterminant sur un deuxième lundi

[Protocole](PROTOCOL.md) · [Code](check.py). Lancer `python check.py` sur chacun des ZIP officiels Binance BTC/USDT des 1er et 8 novembre 2021 épinglés dans le script. Archive du [1er novembre](../20261213_h1_trades_guard_replicate/DAY_01.md) déjà appariée aux minutes ; les chiffres agrégés du [8 novembre pilote](../20261213_valid_tradeclock_skew/REPORT.md) sont reproduits. Une minute UTC conserve les mêmes six événements à travers les stress.

| Décalage inter-flux simulé | Minutes ambiguës le 1er (sur 1 440) | Minutes ambiguës le 8 (sur 1 440) |
|---|---:|---:|
| 0 ms | 3 | 9 |
| ±1 ms | 11 | 17 |
| ±5 ms | 27 | 32 |
| ±20 ms | 90 | 149 |
| ±100 ms | 408 (28,33 %) | 548 (38,06 %) |

À ±100 ms, les groupes de durée des six événements les plus courts sont descriptivement plus ambigus que les plus longs dans les deux journées : sur le 1er, 3/6 à ≤50 ms, 46/103 à 51–250 ms, 127/397 à 251–1 000 ms, et 232/934 au-delà ; sur le 8, 10/19, 80/156, 172/412, 286/853. Les petits groupes ne sont pas représentatifs et aucune causalité de densité ne peut être tirée de ces comptes. Au même stress, 148/181 minutes selon le jour peuvent contenir un événement susceptible de changer de minute, sans réaffectation dans cette simulation. Les seuls offsets extrêmes masquent des résultats admissibles dans 177/245 minutes respectivement.

Le besoin d’une horloge qualifiée ne tient donc pas qu’au pilote. Il s’agit du décalage d’un flux **hypothétique**, pas de mesures de réception d’une plateforme ni d’une comparaison entre venues. Aucun ajustement, cible ou score BTC.
