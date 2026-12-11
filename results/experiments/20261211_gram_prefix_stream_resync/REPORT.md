# GRAM · Le dictionnaire continu retrouve son état sans retour arrière

L’automate a quatre états : deux dictionnaires, chacun avec ou sans début de mot en attente. Le plus court motif qui remet tous les états d’accord est **00**, qui ramène à la règle initiale. **01110** est le premier motif court trouvé qui réunit les états **sans** contenir 00. Les mots déjà émis avant synchronisation ne deviennent pas magiquement communs.

Sur **8 190** mots binaires de longueur 1 à 12, 7 500 atteignent un état certain. Parmi les **4 096** mots de longueur 12, **3 856** le font. Le taux est purement synthétique ; sur BTC, compter la durée d’initialisation et ne comparer que des origines appariées. Un suffixe futur ne change jamais la première synchronisation. Deux lectures via le même JavaScript ; `node research/trame_parallel/gram_prefix_stream_resync.js`. Aucun ajustement ni score.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).