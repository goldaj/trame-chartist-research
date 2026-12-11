# GRAM · Couper au premier démenti d’un écart d’ouverture

Sur **81** paires synthétiques d’écart d’ouverture et de variation en séance, **32** contredisent la direction du pont. Le signe de la variation totale reste dans le sens du pont dans **12/32** contradictions. On trouve **7** valeurs du retour total où les deux découpages (contradiction ou non) sont possibles, et **8** valeurs de la variation depuis l’ouverture avec la même ambiguïté. Ce n’est pas de l’information nouvelle si les deux rendements sont déjà observés : c’est une différence dans la fermeture du segment.

Le pont n’est présent qu’après l’ouverture effectivement connue. L’état reste inconnu après une panne de données, ou sans clôture antérieure. Le test vérifie les préfixes avant et à l’ouverture, avant la variation en séance, et l’invariance par réflexion. Il ne prétend pas voir un franchissement dans une séance jamais observée. Le code émet une frontière de contradiction ; le reste reste ouvert, sans anticiper la clôture.

Prochain test : sur séances NVDA ou S&P avec bases et heures qualifiées, comparer pause-pont et coupe fixe avec exactement les **mêmes rendements** et originations, plus témoin ouverture retardée. Réserver BTC 24 h/24 au panneau de transfert de contexte, ne pas inventer d’ouverture BTC. Aucun fit ni score. [Protocole](PROTOCOL.md) · [Code](pause_bridge.cjs).
