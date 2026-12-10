# GRAM · Le comptage syntaxique se factorise par plages alternées

Tout bloc autorisé (AB ou ABA, A≠B) alterne à chacune de ses arêtes. Une paire égale force donc une séparation dans **toutes** les lectures ; chaque plage alternée maximale de longueur k contribue indépendamment f(k), le nombre de compositions de k en 2 et 3. Le nombre de lectures est leur produit. Pour la coupe binaire de parité, il suffit même de connaître la longueur active et si le produit passé est impair : zéro ou pair interdit le passage, et une lecture locale impaire après une multiplicité locale paire positive a déjà au moins trois possibilités. Cela ne supprime pas l’intérêt éventuel du comptage comme **contenu** d’un token, mais réfute l’idée que le découpage requiert un parseur riche.

Égalité vérifiée sur **65 534 mots / 917 506 préfixes** ; 666 mots ont une première bascule après une paire égale, donc ce n’est pas simplement la longueur de la première plage. Exemple `011010101`, bascule en position 9. Deux rejouages identiques. Les neutres des essais marché nécessitent leur état séparé (ils empêchent de parser le préfixe complet), non inclus dans cette énumération binaire.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_parse_run_factor.js) · [Métriques](metrics.json). Aucun fit ni changement du registre.
