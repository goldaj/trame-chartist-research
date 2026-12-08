# D1-430 CANADACLOCK
Qualification hors marché. [Protocole](PROTOCOL.md) gelé avant contrôle (`4aa2af7`). Les trois niveaux annoncés concordent avec les observations quotidiennes de la série Banque du Canada V39079 via [Valet](https://www.bankofcanada.ca/valet/docs). Tests répétés, empreintes et liens exacts dans les [métriques](metrics.json).

| Communiqué d'origine | Variation | Niveau | Heure prévue par calendrier d'époque | Première origine D1 admissible (UTC) |
|---|---:|---:|---|---|
| [12 juil. 2017](https://www.bankofcanada.ca/2017/07/fad-press-release-2017-07-12/) | +25 pb | 0,75 % | [14:00 UTC](https://www.bankofcanada.ca/2016/07/boc-2017-schedule-fad-mpr-releases/) | 15 juil. 00:00 |
| [4 mars 2020](https://www.bankofcanada.ca/2020/03/fad-press-release-2020-03-04/) | −50 pb | 1,25 % | [15:00 UTC](https://www.bankofcanada.ca/2019/07/bank-canada-publishes-2020-schedule-policy-interest-rate-announcements-release-mpr-other-major-publications/) | 7 mars 00:00 |
| [27 mars 2020](https://www.bankofcanada.ca/2020/03/press-release-2020-03-27/) | −50 pb | 0,25 % | Hors calendrier, heure non établie | 30 mars 00:00 |

Valet date le niveau, pas sa première réception. Le jour civil suivant entièrement écoulé à Toronto, on prend le prochain minuit UTC : ce retard est intentionnel et ne prétend pas mesurer l'heure de publication. Les deux heures prévues ne sont pas des reçus réseau. Le 27 mars, la baisse est annoncée **avec** des mesures d'achat ; une réaction éventuelle ne serait pas attribuable au seul taux. Les trois cas satisfont le contrôle de cohérence, pas un volume suffisant pour un modèle.

[Outil de conversion](../../../research/token_grammar/canadaclock_d1.py) : `python -m research.token_grammar.canadaclock_d1 daily430/private`. Si les corps Valet des trois jours ne sont pas fournis, leurs empreintes sont nulles ; les valeurs lues dans les communiqués ne sont alors pas présentées comme vérifiées par cet outil. Deux sorties locales identiques octet pour octet, fixtures été/hiver. Aucun modèle, score, cours ni réserve ouverte.
