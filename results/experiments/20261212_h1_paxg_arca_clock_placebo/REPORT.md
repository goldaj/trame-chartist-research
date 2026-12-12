# H+1 — Faire suivre l'horloge Arca à PAXG ne donne pas un meilleur signal

[Protocole](PROTOCOL.md) 09b50e1. Rejouer depuis la racine des archives BTC après le [précontrôle H1](../../../research/trame_parallel/gram_h1_origin_timestamp_guard.py), avec les 16 archives PAXG épinglées du [pilote précédent](../20261212_h1_real_yield_gold_interaction/REPORT.md). UTC vérifiée, véritable fermeture anticipée et préfixe testés. 2 177 h / 64 fermetures TRAIN, 8 742 h / 253 fermetures MONITOR (dont bord 2020) ; 17 h avec repli CUT.

| Bras sur 8 742 h communes | BA |
|---|---:|
| CUT | 53,791 % |
| Calendaire/âge seul | 53,461 % |
| Calendaire + PAXG à l'heure Arca | 53,389 % |
| Calendaire + PAXG dernière heure crypto | 53,417 % |
| Calendaire + PAXG cadencé, retard 7 j | 53,438 % |

Candidat 110 réparations et 145 dégradations ; −0,402 pp vs CUT, IC hebdomadaire descriptif −0,759 à −0,033 pp. Trois témoins légèrement meilleurs ; aucun signal de gain. C'est l'horloge appliquée à une même série crypto continue, **pas** le cours GLD, ni un verdict sur les informations propres à l'or hors crypto. Données Binance : agrégats de recherche non commerciale [CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Pas de réserve.
