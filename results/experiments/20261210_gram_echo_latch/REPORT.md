# GRAM · Les files ternaires se réduisent à deux interrupteurs

Dans chaque orientation, la capacité 1 est l’indicateur de la dernière arrivée. Le stock de capacité 2 vaut cet indicateur plus le bit d’écart. Deux arrivées de suite allument le bit, deux services de suite l’éteignent ; après une alternance sa valeur ne bouge pas. Les deux files peuvent donc être remplacées par ces interrupteurs sans changer les frontières. Le silence sert dans les deux orientations ; il ouvre la possibilité d’un vrai intervalle entre épisodes.

Vérifié sur 265 719 mots ternaires. Sur 7 568 premières fermetures strictes, 3 784 se terminent sur un neutre ; un seul neutre peut suffire dans le préfixe (`0021100`, où 2 est le neutre). Un contrôle pertinent est la classe du symbole terminal, à frontière tenue fixe, avant d’ajouter des capacités plus grandes.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_echo_latch.js) · [Métriques](metrics.json). Deux exécutions identiques, aucun marché ni ajustement.
