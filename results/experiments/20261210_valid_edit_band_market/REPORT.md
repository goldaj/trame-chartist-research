# VALID · Borner l’alignement à deux heures suffit presque toujours ici

Avec l’alignement prix-volume borné à ±1 heure au lieu du chemin libre, **1 148 sur 43 800 origines** H+1 changent de première fermeture (713 disparaissent, 435 se déplacent). À J+1, 131 sur 1 826 changent (37 disparaissent, 94 se déplacent). La borne ±2 heures n’en change plus que **48 à H+1 et 24 à J+1**. Le résultat synthétique binaire très court sous-estime donc les écarts avec la limite à une heure sur le support réel de cette grammaire.

Cet audit teste les positions, pas la précision directionnelle. Une prochaine comparaison prédictive pourra isoler ce paramètre à paquet terminal et taille de tête comparables et vérifier à part les coûts des alignements. Contrôle croisé du calcul dynamique, grilles et référence déjà gelées, deux replays privés, aucun ajustement ni accès à la réserve.
