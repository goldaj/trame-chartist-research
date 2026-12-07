# H1-427 · REENTRYORDER : contrôle à durées exactement appariées

À découpage fixé, ajouter quatre valeurs d’ordre aux 7 marges et 6 résumés existants (l’expression « douze/trois » du protocole est une coquille ; les dimensions entre parenthèses sont celles employées). Le témoin conserve les mêmes 70 135 fermetures, les mêmes longueurs par signe, les mêmes 15 049 fragments ouverts, ainsi que l’ordre des signes et toutes les marges. Seule l’affectation des durées observées aux positions des fragments fermés de même signe change. Sur 17 330 origines avec au moins deux fermetures de même signe, 12 040 séquences de durées changent, dont 11 422 avec effet sur l’une des quatre valeurs. Aucun trajet de prix fictif n’est utilisé.

| Bras (43 800 origines) | Précision directionnelle équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Découpage H1-426 sans ordre des durées | 55,704 % | 0,245554 |
| Durées chronologiques | 55,697 % | 0,245553 |
| Durées mélangées | 55,674 % | 0,245552 |

Le vrai ordre fait +0,023 point face au témoin (IC mensuel apparié [−0,022 ; +0,067] point) et −0,007 point face au même découpage sans les quatre valeurs (IC [−0,048 ; +0,034]). Aucun gain établi, ni au score de direction ni face au placebo en Brier. L’expérience teste l’ordre des durées, non l’intérêt de refaire les frontières.

[Code](../../../research/token_grammar/reentryorder_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures et replays byte-identiques ; le calcul H1-426 est reproduit exactement. Un diagnostic de comptage masqué par une variable de boucle a été corrigé avant publication des agrégats ; les prédictions sont identiques avant/après correction. Réserve fermée.