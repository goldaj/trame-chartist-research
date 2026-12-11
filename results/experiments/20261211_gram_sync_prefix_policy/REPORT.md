# GRAM · Le prochain mot peut changer de grammaire sans redécouper l’ancien

Les deux dictionnaires sont auto-délimités. Après le symbole d’index 2, le prochain mot utilise l’autre dictionnaire ; le mot courant garde sa règle jusqu’à sa fermeture. La séquence brute se décode et se reconstruit dans les **512** cas de neuf bits, y compris si l’on coupe le paquet après le quatrième bit puis reprend avec l’état sauvegardé.

Comparée au dictionnaire fixe, la règle change une frontière dans **402** cas. Le paquet se termine au milieu d’un mot dans **160** cas et jeter l’état de lecture change le résultat dans **256** cas. Exemple, `000000110` : la règle dynamique s’arrête au huitième bit avec un mot ouvert, la fixe ferme au neuvième. Aucun bit futur ne réécrit une frontière. À la prochaine étape, comparer durées et perte de prévision, sans supposer que la réversibilité améliore le BTC. Aucune donnée marché.

Deux lectures via le même JavaScript ; `node research/trame_parallel/gram_sync_prefix_policy.js`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).