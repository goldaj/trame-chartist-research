# GRAM — Un bilan intérieur ne garantit plus qu’un lot puisse rester ouvert

Avec des événements de poids ±1 et ±2, la récurrence par comptes restants reproduit exactement **16 383 suites** regroupées en **630 configurations**. Les raccourcis « mettre les positifs d'abord » et « les négatifs d'abord » restent exacts pour la possibilité des sens, mais dans **3 des 150 configurations** à bilan final intérieur, **aucun ordre ne peut éviter la clôture**. Dans les trois, son sens reste ambigu.

Contre-exemple minimal : départ 0, barrière ±2, lot `+2,−2`. Le lot est neutre au total, mais la première étape ferme dans tous les cas, dans un sens qui dépend de l’ordre. Le certificat précédent d’un chemin ouvert valait pour des pas unitaires et n’est pas à extrapoler aux annonces ou aux ruptures pondérées. Avec poids discrets et petits lots, programmer la récurrence sur le multiset ; si la cible porte seulement sur les limites du lot, garder cette sémantique distincte.

[Protocole](PROTOCOL.md) · `python run.py` reproduit le test exhaustif. Aucune conclusion marché.