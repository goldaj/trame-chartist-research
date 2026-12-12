# D1 — Encodeur des deux fenêtres vérifié en fixture

Minuit UTC strict. Une cotation reçue à minuit est exclue; changer les cinq dernières minutes disponibles ne touche que la fenêtre tardive. Supprimer une minute supprime les deux transitions qui y sont connectées, et ne crée pas une transition à distance de deux minutes. Le contrôle de couverture refuse un bloc tardif incomplet. Les deltas des trois descripteurs sont calculés avant tout apprentissage en respectant l’heure de disponibilité fournie à l’encodeur. La valeur de cette heure doit toujours être qualifiée à partir de la source.

**Pas encore de données admises ni de score.** Bitstamp est reconnu dans l’archive, mais l’horodatage et l’intégrité du fichier complet restent à vérifier. [Protocole](PROTOCOL.md), exécuter `node check.js`. Aucun changement de TWIN ou de la réserve.
