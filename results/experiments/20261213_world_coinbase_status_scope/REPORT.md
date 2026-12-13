# WORLD — Deux incidents Coinbase, deux périmètres observés

| Épisode, source Coinbase | Intervalle reconstruit UTC | Portée qualifiée |
|---|---|---|
| [29 janvier 2021](https://www.coinbase.com/blog/incident-post-mortem-january-29-2021) | 12 h 25–17 h 31 (**306 min**, PST) | Application client et fonctions d'achat/vente intermittentes ; trading sur Coinbase Pro déclaré non touché |
| [19 mai 2021](https://www.coinbase.com/en-ca/blog/incident-post-mortem-may-19-2021) | 12 h 50–14 h 38 (**108 min**, PDT) | Web/app et API Pro en partie inaccessible ; pas de preuve dans le rapport d'une suspension entière du marché BTC/USD |

Les deux horaires décrivent le déroulement après coup, pas la première annonce publique. La page du 29 janvier porte le 5 février ; la page du 19 mai affiche une date de signature antérieure à l'incident, incohérente avec le récit. Ne pas s'en servir comme horloge. Les recherches n'ont pas livré un avis contemporain horodaté permettant d'avancer l'information au début affiché. La différence de cinq mois est seulement du fuseau saisonnier pour la conversion (+8 h le 29 janvier, +7 h le 19 mai).

Dans TRAME, séparer indisponibilité du canal client, latence API, interruption de cotation et signal d'avis public. Ce sont deux exemples d’annotation de qualité des sources, pas des événements assurément connaissables au moment de prévoir. Le second rapport indique que le mouvement de marché précédait l’incident : la panne n'est pas une source exogène supposée. [Protocole](PROTOCOL.md) · aucun cours, score ou compte interrogé.