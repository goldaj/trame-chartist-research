# Horloge de masse : découper sans inventer l'ordre à l'intérieur d'un paquet

Pour L unités d'un token dans un paquet de P positives et N négatives, le nombre de positives minimal est `max(0,L−N)`, maximal `min(L,P)`. Toute valeur entière de cet intervalle se construit en plaçant le nombre voulu de positives dans ces L positions. Les paquets sont indépendants pour **un token donné**, donc la somme de ces intervalles donne exactement ses possibilités. En revanche, des tokens partageant un paquet ne sont pas indépendants : maximiser les positives de l'un peut en priver l'autre.

| Taille de token | Tokens fermés | Ambigus | Fermetures supplémentaires au même timestamp | Accords de deux tris uniformes néanmoins ambigus |
|---|---:|---:|---:|---:|
| 3 | 1 059 | 421 (39,8 %) | 48 | 72 |
| 5 | 527 | 149 (28,3 %) | 0 | 4 |
| 8 | 166 | 52 (31,3 %) | 0 | 0 |

584 configurations de paquets par taille ; égalité exacte vérifiée pour tous les intervalles en énumérant les permutations, conservation de la masse, miroir, et invariance des tokens déjà fermés si on ajoute un paquet. Exemple à taille 3 : [0+,1−], [1+,2−], [1+,2−]. Les deux tris uniformes donnent un signe négatif au deuxième token, mais sa masse positive peut aller de 0 à 2, donc son signe peut être positif. Ne pas traiter les 48 fermetures supplémentaires au même timestamp comme de nouvelles dates d'information. Aucun prix lu, aucun score prédictif. Reproduction : `node volume_clock_packet_bounds.js`.
