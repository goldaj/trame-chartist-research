# GRAM : un expert n’obtient du crédit qu’après réception de la réponse

28 672 préfixes/projections testés, sans aucun changement rétroactif. Des réponses se présentent hors ordre, et une réponse arrivée à l'heure exacte de la décision est encore indisponible selon la convention gelée. Le lecteur qui crédite par origine, au lieu de respecter la réception, change au moins un choix dans **2 880 des 4 096** fixtures. Le cas d’un vote manquant ne fournit jamais une victoire à l'autre expert.

Un arbitre peut agir à chaque origine mais n’a que les observations mûres à cette date. Pour une évaluation réelle, fixer horodatage du résultat, règle de frontière et données manquantes avant de rejouer ; ne pas assimiler ce contrôle à une amélioration prédictive. [Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`). Aucun marché ni accès à la réserve.
