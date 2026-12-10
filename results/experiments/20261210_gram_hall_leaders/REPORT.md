# GRAM · Trois leaders possibles sans départage arbitraire

Les classements sont durée cumulée, nombre d'épisodes et dernière apparition. Si deux lettres sont ex æquo dans une source, on ne fixe pas une lettre de manière arbitraire : la règle cherche l’existence de trois leaders distincts et vérifie en même temps qu'aucune lettre ne puisse être en tête dans les trois sources.

Sur 531 441 mots ternaires : **384 744** coupes avec la condition (72,4 %), contre 439 344 en autorisant le consensus. La condition anti-consensus retire 54 600 coupes et en retarde 76 908. Si l’on exige trois chefs distincts pour *tous* les départages, il n’en reste que 30 288 ; la version sans égalités à aucun rang reproduit les 8 220 coupes du contrôle de la tresse. Exemple `00120…` : à quatre lettres, les meilleurs ensembles sont durée {0}, épisodes {0,1,2}, récence {2}. Le choix 0,1,2 est possible sans chef commun aux trois.

Condition de Hall et énumération des six permutations concordent pour chaque préfixe ; invariance et suffixes vérifiés par échantillon déterministe. Deux rejeux, aucun marché. Tester la règle contre le témoin qui autorise le consensus sur le même masque et contre la durée seule. Rejouer : `node research/trame_parallel/gram_hall_leaders.js`.
