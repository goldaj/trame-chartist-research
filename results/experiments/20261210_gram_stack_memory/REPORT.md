# GRAM — conserver l’histoire d’une pile qui se vide

L'aire sous la profondeur conserve de l'ordre que la durée et les proportions effacent. Exemple : `[2,2,−2,2,−2,−2]` et `[2,−2,2,2,−2,−2]` ferment à la sixième lettre, avec profondeurs maximales de deux et mêmes fréquences. Mais les aires en temps actif valent **7** et **5**.

Sur **390 625** mots synthétiques, 28 260 ferment, avec 5 220 préfixes distincts. En tenant fixes durée, histogramme exact et profondeur maximale, l'aire physique distingue des chemins dans **42 des 54** groupes ; l'aire en temps actif en distingue dans **22**. La différence vient en partie de la position des zéros ; elle ne se réduit pas aux absences de transactions, puisque le contre-exemple en temps actif n'a aucun zéro.

Essai suivant à prévoir à frontière strictement identique : tester séparément aire en temps actif et aire physique, puis les comparer à profondeur maximale seule et à un témoin qui conserve le placement des neutres. Ne pas sélectionner sur cette énumération de formes, ni confondre information supplémentaire et pouvoir prédictif.

Contrôles préfixe et inversion des signes, deux exécutions identiques ; `node research/trame_parallel/gram_stack_memory.js`. Aucun prix ou score BTC.
