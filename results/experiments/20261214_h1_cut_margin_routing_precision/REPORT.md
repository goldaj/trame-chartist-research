# H+1 : la petite marge repère plus d’erreurs, mais de loin pas assez précisément

CUT **55,714 %** sur 43 800 origines. À marge ≤1 point de probabilité, 4 466 heures et 2 128 erreurs ; poids d’erreurs **4,86 points** contre **4,54** pour le témoin médian (4,39–4,65). Les bandes ≤2 et ≤5 points montrent aussi un enrichissement descriptif par rapport aux témoins appariés par mois, heure et signe prévu. Contrairement au [diagnostic J+1](../20261214_d1_twin_margin_error_budget/REPORT.md), la petite marge a donc ici une certaine valeur de repérage sur l’historique.

Mais même dans la bande ≤1, pour atteindre 60 % il faudrait récupérer **88,2 %** du poids d’erreurs de la bande sans aucune nouvelle erreur (plafond parfait **60,573 %**). Si le routeur inverse **5 %**, **10 %** ou **20 %** du poids total du benchmark, sa précision pondérée minimale parmi les inversions est respectivement **92,86 %**, **71,43 %** ou **60,71 %**. En effet, pour un poids (a) d’inversions et une précision (p), le gain est (a(2p-1)). À 10 % d’inversions, la bande étroite de 1 point ne contient même pas assez d’erreurs pour atteindre la cible théorique, puisqu’elle n’offre que 4,86 points de réparations contre 7,14 requis.

Le résultat porte sur où se trouvent les erreurs, pas sur la capacité à les identifier individuellement. Les quantiles de témoins ne sont pas un intervalle confirmatoire ; aucun nouveau seuil ou modèle choisi, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](h1_cut_margin_routing_precision.py) · [Mesures](metrics.json).