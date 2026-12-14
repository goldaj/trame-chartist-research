# GRAM — un bulletin de révision ne doit pas compter comme un nouveau mois

Avec un pont vers la dernière période déjà connue, le changement de dernière valeur est exactement la somme du mouvement au même millésime et de la révision du pont. Une édition corrigeant la même période avance l’horloge de publication, mais pas celle des innovations. Un trou coupe le mot : il n'autorise pas de fabriquer les mois intermédiaires.

Sur **6 561 séquences synthétiques**, le cumul naïf déclenche seul 2 612 fois, le cumul des innovations seul 322 fois, et dans 146 cas les deux déclenchent de signe opposé. Sur **32 805** insertions de révision seule, aucune frontière ne change dans l'horloge des innovations ; son heure de diffusion peut changer. Dans une fixture simple, quatre éditions révisent chacune le pont de −1 mais chaque nouvel écart au sein de l'édition vaut 0 : le raccord naïf produit une baisse et la grammaire d'innovation ne voit aucun mouvement.

Ce contrôle décrit l'identité de mesure et les portes causales, pas l'effet d'un bulletin sur BTC. Les révisions publiées restent un **autre** champ qui peut être testé séparément avec leurs heures propres. Reproduction : `python gram_release_revision_only_guard.py`. Aucun prix, fit ni réserve.
