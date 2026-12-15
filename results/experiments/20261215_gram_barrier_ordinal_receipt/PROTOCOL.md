# GRAM — Frontière horodatée à l’identique, ordre de réception

Fixture sans marché, sans fit, sans réserve. Un instant de décision n’est pas toujours un point unique dans la file de réception. Hypothèse : une frontière définie par le curseur du journal et non par le seul horodatage reproduit le token réellement disponible.

Grille exhaustive : 2 états antérieurs × 2 signes macro × 2 derniers tokens × 2 cibles × 24 permutations des quatre éléments (macro, token, décision, révélation). Tous les éléments de ce mini-lot ont le même horodatage UTC affiché ; la permutation est le seul ordre attesté. Même contenu, même instant, mêmes variables pour les trois encodeurs.

- Exclusion stricte : aucun élément horodaté comme la décision.
- Inclusion inclusive : prend tout le lot, dont les réceptions après décision ; **témoin non causal**.
- Curseur du journal : applique uniquement les événements de contexte précédant la barrière de décision. Le canal cible ne peut jamais fournir un élément du token. Une cible arrivée avant ou à la décision rend le cas impropre à mesurer le prochain token, indépendamment de l’encodeur.

Contrôles prévus : reconstruction exacte du contexte disponible, invariance du token par mutation du suffixe après décision, et contrôle sur sous-ensemble où les deux entrées ont été reçues. Pas de modèle ni de score BTC ; aucun changement de protocole de marché. Sans curseur attesté, ne pas inventer l’ordre ; utiliser l’exclusion stricte. Suite seulement si les contrôles distinguent gain d’information causal et reconstruction artificielle.
