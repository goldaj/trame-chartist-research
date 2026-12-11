# Excursion robuste : audit des deux enveloppes

Deux exécutions identiques : 65536 mots, 8648 fermetures, certification avant fermeture dans 8648 cas, 65536 permutations faibles invariantes. Histogramme : `[56888,0,0,0,0,1280,3456,1632,2280]`.

La trajectoire basse choisit −1 à chaque lettre faible. Si elle touche +3 avant −3, toute trajectoire touche +3 sans avoir pu toucher −3 auparavant : elle ne passe jamais sous la basse. La réciproque vient du fait que la basse est une trajectoire admissible. Symétriquement, il suffit que la haute touche −3 d'abord pour le signe opposé. Ensuite, l'intervalle final doit contenir strictement zéro. Coût linéaire en longueur, mémoire constante. Le signe brut des lettres faibles est absent de la frontière, mais pas de tous les contrôles. Aucun score BTC ni nouvelle grammaire.
