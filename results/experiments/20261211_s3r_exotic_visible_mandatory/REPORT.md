# H1-1135 — Pas de passage obligé distinct à distance égale

Le contrôle synthétique a arrêté le programme avant toute lecture marché : calcul dynamique et parcours exhaustif concordent pour les 243 mots de longueur cinq, mais aucun couple qualifiant n’existe. Il n’y a pas de score.

**Raison pour toute taille.** Avec la visibilité horizontale stricte, deux arêtes ne peuvent pas se croiser : si i<k<j<l, i→j impose niveau(k)<niveau(j), alors que k→l impose l’inverse. Pour atteindre un sommet cible, soit g le voisin le plus éloigné du sommet courant sans dépasser la cible. Tout chemin monotone qui prend d’abord un voisin plus proche doit ensuite passer par g avant d’aller plus loin ; sinon sa première arête qui passe au-delà croise l’arête directe vers g. Remplacer le détour par l’arête directe raccourcit le chemin. Le plus court chemin est donc unique par récurrence. À distance égale ≥2, les deux canaux ont nécessairement des sommets intérieurs obligatoires.

Hypothèse réfutée, aucun calcul historique et aucun nouveau canon. Le code figé reste tel quel. Si une visibilité par interpolation autorisant les croisements est retenue, ce sera un autre protocole, pas une modification rétroactive.
