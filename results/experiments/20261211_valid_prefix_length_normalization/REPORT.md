# VALID · Un token plus facile à prévoir ne rend pas le flux plus prévisible

Sur des bits indépendants dont **80 %** valent 1, le dictionnaire adaptatif fait passer la perte optimale de **1,299 à 1,112 bits par token**. Il raccourcit aussi les tokens de **1,800 à 1,541 bit en moyenne**. Une fois ramenée à la même quantité d’information d’entrée, la perte est **0,722 bit par bit** pour les deux dictionnaires. Si seulement 20 % des bits valent 1, l’adaptatif allonge plutôt les tokens, toujours sans changer l’entropie au bit entrant.

L’état du prochain dictionnaire est décidé par le dernier mot ; sa fréquence en régime stable est vérifiée par identité, tous les mots sont réversibles. La comparaison d’un futur test TRAME doit donc donner la perte **par pas d’entrée** et la **durée moyenne**, en plus de la perte par token et de la direction à H+1/J+1. Aucun score de BTC, aucune conclusion de rentabilité.

Deux lectures via le même JavaScript ; `node research/trame_parallel/valid_prefix_length_normalization.js`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).