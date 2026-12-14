# WORLD — la pagination Kraken avance sur une séance chargée

Deux réponses publiques HTTP 200, 500 lignes chacune et curseurs avancés. En **10,08 secondes** de requêtes, les valeurs couvrent **260,71 secondes** de temps de marché à partir de l'ancre du 19 mai 2021 à 12:00 UTC. Côté disponible sur les 1 000 lignes, aucun recul d'horloge, 1 000 lignes avec identifiant dont **un doublon** (999 identifiants distincts) et une rupture de consécutivité. Le pilote ne prouve pas l'absence de trous sur une heure : il faut vérifier le contenu des lignes partageant un ID et le chevauchement aux limites avant agrégation, plutôt que compter les lignes paginées comme des transactions uniques.

Le résultat prouve que le curseur public peut avancer dans une fenêtre active, pas que les requêtes à l'unité donnent un corpus dense dans le budget. Une heure au même régime n'est pas mesurée. Les timestamps sont de marché, pas de réception. Ne pas lancer un téléchargement continu sur la base de cette seule fenêtre.

Reproduction : `python world_kraken_dense_cursor_pilot.py` (deux pages, aucun retry, un module auxiliaire). Pas de prix individuels, aucun score ou accès à la réserve.
