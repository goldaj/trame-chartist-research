# VALID · Un saut fortement déséquilibré peut-il dissocier date et existence ?

Suite des contrôles à sauts bornés, fixer la fixture **corps [1,−2,2,−1] et sauts {−4,+1,+1,+1}**. Tester toutes ses permutations distinctes, vérifier première date et signe, extrema à chaque instant, et décider séparément (i) fermeture inévitable, (ii) sens certain, (iii) opposition simultanée même heure. Pas d'usage du suffixe avant sa disponibilité : le résultat porte sur un histogramme déjà connu.

Contrôle de portée : corps et sauts à valeurs entières de −4 à +4, comparer l'énumération des ordres et le certificat synchrone pour toutes les longueurs 1 à 3 ; à longueur 4, garder le corps de la fixture et varier tous les histogrammes de quatre sauts pris dans ces neuf valeurs. Donner le premier cas qui sépare l'inévitable du simultané, et la première longueur observée dans ces périmètres, sans généraliser aux fenêtres non explorées. Aucun score, fit ou réserve, CPU ≤60 s.
