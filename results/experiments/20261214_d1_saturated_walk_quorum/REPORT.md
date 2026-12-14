# J+1 — quatre fenêtres minute ne récupèrent pas de gain

Sur 729 jours appariés 2020–21, l'état saturé et le rendement net donnent un quorum sur 255 et 438 jours, dont 153 en commun et 61 oppositions. La comparaison la plus informative est à support commun : les deux perdent face à TWIN.

| Bras | Même lot 729 jours | 1 826 jours avec repli |
|---|---:|---:|
| TWIN | 56,473 % | 54,521 % |
| Marche saturée (masque propre) | 53,204 % | 53,215 % |
| Rendement net (masque propre) | 50,347 % | 52,106 % |
| Marche saturée (quorum commun) | 54,537 % | 53,749 % |
| Rendement net (quorum commun) | 54,362 % | 53,682 % |

Sur quorum commun, 34 réparations pour 48 dommages (état) ; 35 pour 50 (rendement). Différence état vs TWIN −1,936 point, intervalle descriptif par mois [−4,246 ; +0,444]. Le petit avantage nominal par rapport au rendement n'est pas une promotion. Ce n'est pas une réplication temporelle indépendante du pilote Bitfinex ; prix et flux ne mesurent pas la même chose. Précontrôle UTC (trois fixtures) passé, dernière fenêtre close à t−1h, aucun modèle ajusté.

Reproduction : `python d1_saturated_walk_quorum.py` depuis la racine des sorties gelées, avec les deux CSV et TWIN épinglés. Aucun prix individuel ni réserve ouverte.
