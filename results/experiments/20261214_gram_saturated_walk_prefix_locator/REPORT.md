# GRAM — retrouver la première fusion avec les sous-blocs

Une carte finale ne code pas l'instant précis, mais une hiérarchie des mêmes cartes permet de le retrouver. Si la moitié gauche fusionne l'intervalle d'états, la première fusion y est ; sinon les images des deux extrêmes à la fin de la gauche suffisent pour chercher dans la droite. Une paire fusionnée ne diverge plus car les mises à jour sont déterministes.

**65 610 comparaisons** contre balayage pas à pas, zéro divergence, 33 308 mots-intervalles avec fusion. Au plus **4 cartes consultées** pour 8 pas (2,523 en moyenne, car sans fusion une seule consultation). Résultat valable pour une structure déjà construite : 15 cartes pour 8 feuilles, construction linéaire et stockage linéaire, pas une accélération gratuite sur un seul passage. Il se prête aux requêtes sur blocs réutilisés, pas à l'anticipation de données futures. Pour une prévision, les feuilles après le cutoff ne peuvent pas figurer dans la carte interrogée.

Exécution `python gram_saturated_walk_prefix_locator.py`. Aucun marché ni score. Après les tests H+1/J+1 négatifs de cette famille, aucune raison de la retuner sur le même lot ; réutiliser seulement cette méthode de comparaison exacte entre échelles.
