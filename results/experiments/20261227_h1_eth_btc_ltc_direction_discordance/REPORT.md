# Nouvelle source ETH native H+1 : désaccord de trois actifs

[Qualification ETH](SOURCE_GATE.md), [protocole](PROTOCOL.md) épinglé `249fb1fe33c4efc6e34dc98c967f8264284453e5`, [correction import avant fit](CORRECTION.md) `de1e75243be3f01c761b8fc77e439aef907d3ed7`. 2928 bougies ETH natives historiques nouvellement acquises, aucune lacune ; 12 fichiers BTC/LTC/ETH SHA-256 vérifiés, 1452 TRAIN,1448 TEST (717/731). Deux sorties identiques (SHA-256 résultat natif `09192fc0376ea64bf331c29e440df2e8c8ce5deefa372499bf54d766ed3c007a`). UTC, support commun, trois cibles, 21 ajustements. Aucune réserve ni transaction. Usage scientifique non commercial.

| Cible | LAST | P1 | P2 | BOTH | COUNT | LAG | DISCORD |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57,261 | 57,261 | 57,261 | 54,196 | 55,883 | 57,261 | 57,261 |
| LTC | 53,545 | 52,645 | 53,545 | 52,845 | 53,545 | 53,545 | 53,545 |
| ETH | 55,261 | 55,261 | 55,261 | 54,779 | 54,779 | 55,261 | 55,261 |

BA en %. **BTC** : LTC/ETH divergent sur363/1448 heures ; compte et retard diffèrent990/1448. Malgré ces informations distinctes, P1, P2, LAG et DISCORD produisent exactement LAST57,261 %. BOTH54,196 % (69 réparations/114 dommages, borne−4,554 pp), COUNT55,883 % (25/44, borne−2,241). Pas de gain. **ETH** : pairs en désaccord354/1448, LAST55,261 % ; BOTH/COUNT54,779 % (72/79, borne−1,797). Aucun changement avec pairs individuels, retard, désaccord seul. **LTC** : LAST53,545 %, P1/BOTH inférieurs, autres exactement LAST. Aucun modèle ne dépasse son témoin local. La nouvelle source ETH est néanmoins un actif distinct utilisable pour d'autres hypothèses avant 2022, pas de signal directionnel confirmé. Horloge de disponibilité réelle non attestée ; pas de conclusion pour modèle de production. CUT non apparié, réserve fermée, pas de promotion. Droits des données tierces conservés et aucune redistribution brute. 

[Code](runner.py) · [Métriques](METRICS.json).