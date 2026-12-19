# Un routage causal peut battre une coupe fixe à alphabet constant
[Protocole](PROTOCOL.md) · [Code](fixture.js). Support exhaustif de 256 exemples construits, cible et alphabet exactement équilibrés. Double exécution identique.

| Règle, un bit transmis | Décodage identité | Maximum avec table binaire |
|---|---:|---:|
| Routage fondé sur le premier bit | 256/256 | 256/256 |
| Deuxième bit seul ou dernier bit seul | 192/256 chacun | 192/256 chacun |
| Routeur piloté par le troisième bit (placebo) | 192/256 | 192/256 |
| Routeur inversé, ou une des six autres positions fixes | 128/256 chacun | 128/256 chacun |

Le régime connu dit **où lire**, pas **quoi lire**. Le gain disparaît quand on le remplace par un autre bit. Le test fournit un exemple minimal où le même volume transmis s'avère plus utile selon la règle de découpe. Il ne prouve pas qu'un état détectable donne une telle information sur les marchés : il faudrait montrer qu'il désigne le bon bloc à partir du passé, sur une autre cohorte. La comparaison porte sur les huit positions fixes, pas sur tout encodeur statique booléen (qui pourrait implémenter la même fonction). Aucun prix, modèle de marché ou accès à la réserve.