# GRAM — Une dernière ligne n'est pas forcément le dernier état du carnet

Sur **81 paires de groupes synthétiques** à deux cotations, la règle « inverser d’après la dernière ligne » déclenche 18 coupes. **Seules deux** sont garanties quel que soit l'ordre réel au sein d'un groupe. Inverser les lignes de chaque groupe change la sortie dans **30 cas**. Aucune fausse certification sur les quatre ordres compatibles de chaque cas.

Exemple : le premier groupe contient deux états vendeur ; le suivant contient un état vendeur et un acheteur de même timestamp. Si le fichier imprime l'acheteur en dernier la règle naïve bascule, mais il existe un ordre compatible où le groupe reste vendeur. Le token robuste code **inversion possible, pas certaine**. Les deux groupes n'ont pas besoin de contenir des cotations identiques : deux cotations différentes peuvent appartenir à la même classe de signe.

Test de structure seulement. Sur le marché, ne pas attendre un message au-delà de l'origine pour prouver qu'un groupe est terminé ; appliquer une borne de réception et traiter un groupe ouvert comme non admissible. Vérifier si BitMEX fournit un ordre de séquence exploitable avant d'attribuer l'incertitude à la nature du marché. Aucun score BTC.

[Protocole](PROTOCOL.md) · [Code](fixture.js), `node fixture.js`.
