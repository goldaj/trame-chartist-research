# H1-687 VENUESTATUSCLOCK — pannes publiques : le récit n’est pas le signal

[Protocole](PROTOCOL.md) gelé avant collecte (346c4c6a90d7f3ba741d90f1ac7e8783bde44dd1). Sur les trois dates préfixées, **aucun premier bulletin d’époque horodaté n’est qualifié**. Cela ne signifie ni qu’il n’y a pas eu de panne, ni qu’aucun message n’a été publié. Aucun backtest BTC.

| Date recherchée UTC | Source primaire et constat | Admissible H1 |
|---|---|---|
| 8 janv. 2021 | [Bilan publié le 8 janvier](https://www.coinbase.com/blog/brief-incident-post-mortem-january-6-7-2021) sur des problèmes des 6–7 janvier. Le 7 : impact 15 h 32–20 h 36 UTC, dit rétrospectivement ; Coinbase rapporte que le négoce Exchange par API n’était pas affecté. Le 8 est la date de l’article, pas celle de cette panne. | Non |
| 19 mai 2021 | [Bilan Coinbase](https://www.coinbase.com/blog/incident-post-mortem-may-19-2021) : impact rétrospectif 12 h 50–14 h 38 UTC, web/mobile/Pro ; API Pro partiellement inaccessible et diffusion des données sous charge. Ne pas en déduire arrêt du moteur d’appariement. L’en-tête du billet affiche même le 27 mars alors que le texte documente le 19 mai : pas d’horloge d’émission utilisable. | Non |
| 7 sept. 2021 | Aucun bulletin primaire d’époque horodaté vérifié par les recherches ciblées. | Non |

[Historique retail](https://status.coinbase.com/history) et [historique Exchange](https://status.exchange.coinbase.com/history) atteignables en vue publique ; aucune entrée de ces dates obtenue en vue texte. Les essais bornés de paramètre 2021/mois, pagination, ancien domaine Pro et endpoint JSON n’ont pas donné le bulletin historique. Ne pas répéter ces mêmes chemins ; si une archive point-en-temps est retrouvée, la condition est **heure du premier bulletin** puis première H1 strictement ultérieure (+1 h en sensibilité). Une annonce publique peut suivre la panne, laquelle peut elle-même suivre un choc de marché. Un témoin de volatilité aligné serait alors indispensable.

Rejeu des conversions et du refus de générer un token sans bulletin : `node research/token_grammar/venuestatusclock_h1.mjs`, résultat identique sur deux appels. [Métriques](metrics.json). Pas de cours exploité, de cible, de réserve ni d’ordre.
