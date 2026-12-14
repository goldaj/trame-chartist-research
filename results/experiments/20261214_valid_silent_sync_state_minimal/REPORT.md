# VALID · La largeur de l'incertitude ne suffit pas pour découper

L'[automate à silences](../20261214_gram_silent_synchronizing_automaton/REPORT.md) a **10 intervalles ouverts accessibles** et un état fermé absorbant. Le raffinement des états donne **2, 5, 9 puis 11 classes** pour des suffixes de 0, 1, 2 et 3 pas. Il reste exactement **11 classes à l'équilibre** : aucun couple accessible ne peut être fusionné sans changer la frontière d'un futur mot. Vérification indépendante des 55 paires par recherche en largeur : 10 séparées immédiatement, 32 par une lettre, 10 par deux, 3 par trois.

Parmi les 10 paires d'états à largeur identique, 7 divergent en une lettre, 2 en deux et 1 seulement en trois. Exemple : [1,3] et [0,2] ont tous deux largeur 2. Un silence transforme le premier en singleton {2}, mais le deuxième en [1,2], encore ouvert. L'intervalle exact (ou son identifiant discret) est donc nécessaire pour reproduire tous les temps de fermeture, même si sa largeur sert de témoin utile.

Cette minimalité concerne la grammaire annoncée à cinq niveaux et l'alphabet fixé. Elle ne dit rien de la détection d'un régime BTC, de la fréquence des états réels ou du prochain prix. Aucun fit, marché, label ni réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
