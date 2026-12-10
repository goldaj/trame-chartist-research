# GRAM — un état linéaire pour deux traversées du même pivot

Pour chaque première ancre, il suffit de mémoriser (1) la plus haute deuxième ancre déjà disponible, (2) si l'on a déjà vu un témoin entre les deux, et (3) la plus haute deuxième ancre qui précédait un témoin inférieur. Si le nouveau point est inférieur, (2) suffit ; s'il est intermédiaire, (3) vérifie que la même paire existait déjà. Tout l'état se calcule avant d'ajouter la nouvelle lettre aux ancres. Temps O(n²), état O(n) au lieu de conserver tous les couples.

Aucun écart avec la définition exhaustive sur **362 880 permutations** de neuf rangs et **16 384 mots** avec égalités. Avec rangs distincts, l'ancre partagée ferme dans 321 294 fenêtres (88,54 %) : **138 876 retards réels** et 32 118 suppressions par rapport à la règle libre. Pour `[0,2,3,1]`, le témoin intérieur utilise les ancres [0,3] et le témoin inférieur [2,3] : la règle libre ferme, la règle partagée non. Sur quatre rangs discrets et sept lettres, seulement 1 932 clôtures strictes contre 5 894 libres.

La version rapide ne change ni les motifs ni la prédiction ; elle rend falsifiable un essai à fenêtre plus longue sans conserver toutes les paires. C'est l'égalité synthétique qui est établie, pas une accélération mesurée sur le corpus. Deux exécutions identiques ; `node research/trame_parallel/gram_pairedpivot_stream.js`.
