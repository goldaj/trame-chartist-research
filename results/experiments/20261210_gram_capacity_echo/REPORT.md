# GRAM · Les épisodes des files opposées se touchent

Sur 32 752 mots, 16 232 finissent au moins une excursion de chaque sens ; **aucun** ne présente les deux derniers épisodes strictement disjoints. Ce n’est pas un manque d’échantillon : après la première paire égale, le signe de l’excursion active est celui de la dernière paire égale reconnue. Une paire égale du signe inverse met fin à l’épisode courant et commence l’autre **au même instant**. Une alternance de signes ne change pas cette orientation. Ainsi, sitôt deux excursions terminées disponibles, elles partagent leur borne, et la fenêtre strictement disjointe ne peut jamais fermer sur cet alphabet.

La suite utile n’est pas de tester ce prédicat nul sur BTC, mais de comparer une nouvelle règle qui autorise la jonction (un doublet change d’orientation) à son témoin direct sur les doublets, ou de donner un vrai rôle au silence. Ne pas compter les files opposées comme deux sources indépendantes.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_capacity_echo.js) · [Métriques](metrics.json). Deux exécutions identiques ; aucun prix ou fit.
