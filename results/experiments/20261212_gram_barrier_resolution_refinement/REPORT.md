# Les sous-bougies rétablissent l’ordre des doubles franchissements

[Protocole](PROTOCOL.md) · [Code](check.py). Deux semaines Bitstamp fixées avant calcul, 20 160 minutes complètes, **334 heures** avec heure précédente admissible. L'OHLC horaire révèle **36 doubles franchissements** des extrêmes précédents sans les ordonner. Regroupement de ces mêmes minutes par cinq : **les 36 sont résolus**, sans conflit avec M1 qui les résout aussi.

Le raccourci hausse→bas d'abord, baisse→haut d'abord donne le bon ordre **30/36 (83,33 %)** mais en fabrique un mauvais dans 6 cas. Le témoin uniforme bas d’abord donne **16/36**. Le token complet à M1 est attesté au plus tôt à la minute 6 et au plus tard à la minute 59 de l'heure sur ce lot (médianes 38 et 42 selon la semaine). On ne peut publier la paire au premier passage puisqu'on ne sait pas si le second surviendra. Une paire dont les premiers franchissements tombent dans la même sous-bougie reste ambiguë, même s'il n'y en a pas eu dans ces 36 cas ; la fixture le couvre.

Cette mesure est une fiabilité de représentation et non un score de prévision. Il faudra répéter sur des semaines distinctes, puis tester le gain par rapport à une représentation H1 à couverture égale. Aucun prix, ordre individuel ou label n'est publié.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_gram_barrier_resolution_refinement/check.py`.