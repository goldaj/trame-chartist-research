# VALID — Les quatre bras DVOL pourraient corriger assez d'erreurs, seulement si l'on connaît les réponses
Sur les deux lots de **104 jours**, TWIN fait **54,02 %**. En supposant un choix rétrospectif entre TWIN et quatre bras centrés (spot, DVOL, fusion, fusion retardée), la seule information agrégée contraint le plafond oracle entre **61,16 % et 72,02 %**. Selon le recouvrement, les bornes correspondent respectivement à 8 hausses corrigées et aucune baisse, ou à 5 hausses et 13 baisses corrigées. Les bornes ne décrivent pas des sélecteurs réalisables : elles explorent des allocations arithmétiquement compatibles avec les tableaux, pas des règles de marché.

Ce que l'on peut en tirer : « aucun bras seul ne dépasse TWIN sur l'ensemble » n'implique pas « aucun bras ne contient de correction utile ». Le prochain audit doit mesurer le chevauchement effectif puis vérifier les corrections sur des circonstances identifiables avant la réponse. Aucune priorité prescrite à partir de ces seules bornes, pas de réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Calcul](check.js) · [Bornes et allocations](results.json).
