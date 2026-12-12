# VALID — Une frontière de cotation ne devient observable qu’à sa réception

Sur **524 880 couples synthétiques chemin–origine**, replay des cotations déjà reçues et calcul par lot suivi d’une coupure à l’horodatage de réception de chaque émission concordent **dans 100 % des cas**. Les deux raccourcis ne concordent pas :

| Méthode | Suite de tokens différente | Dernier token différent |
|---|---:|---:|
| Émission rétrodatée à la réception précédente | 115 308 (21,97 %) | 111 816 (21,30 %) |
| Tri et émissions à l’horloge d’événement | 118 524 (22,58 %) | 106 644 (20,32 %) |

Exemple : trois intervalles [0,0] reçus aux instants 0,1,2. Une cotation [1,1] prend effet à l’instant 3 mais n’arrive qu’à 4. Avec la règle stricte « reçu avant l’origine 4 », aucun token hausse n’est visible ; les deux horloges incorrectes en montrent un. Le tri événementiel peut en outre permuter deux observations. Cette expérience fixe deux champs distincts : frontière descriptive et disponibilité réelle de l’émission.

Ce sont des fréquences de fixture, pas des taux de fuite du marché. Une archive qui publie un timestamp sans confirmer la réception doit garder cet état inconnu ou justifier une hypothèse explicite de latence avant tout test prédictif. Rejouer : `node check.js`, sans dépendance. [Protocole](PROTOCOL.md), aucun marché ni réserve lue.
