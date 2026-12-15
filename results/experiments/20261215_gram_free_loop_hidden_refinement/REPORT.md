# GRAM · Interpoler les bougies peut inverser une boucle sans changer les clôtures

Sur 15 625 chemins synthétiques, chaque pas ±2 est décomposé en deux pas unitaires monotones. Clôtures d'origine et variation absolue cumulée conservées exactement. Le mot ne peut être rendu visible qu’à la clôture de la bougie qui le contient.

- **Boucle libre :** 12 450 chemins en donnent une avec les seuls points observés, 14 168 avec les points intermédiaires insérés. 1 718 boucles apparaissent ; 2 274 signes s’inversent, et 4 570 premières fermetures deviennent plus précoces à l’échelle des bougies. Exemple : `[-2,-2,+1,-1]` donne aire positive au 4e pas observé, mais aire négative au bord du 3e si les pas de −2 sont dédoublés.
- **Boucle stricte :** 2 260 occurrences disparaissent toutes. Avec les pas unitaires, parcourir les deux côtés de l’ancre impose de la visiter entre les deux ; la règle examinée repart de sa visite la plus récente, donc ne peut pas produire ce passage strict dans un seul retour. Ce n’est pas un échec du code, mais une dépendance de la définition au saut discret.

Les 187 500 contrôles de préfixe et les témoins de réflexion passent. Une densification synthétique ne constitue pas un témoin légitime si elle est présentée comme une simple montée en résolution : elle change le token lui-même. Pas d’interpolation ni de déduction sur de vrais marchés dans ce test. Rejouer `python check.py`.
