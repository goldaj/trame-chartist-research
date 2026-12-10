# VALID · Ce masque de parution ne permet pas d’atteindre 60 %, même à l’oracle

En corrigeant **toutes les erreurs** de CUT/TWIN dans les 24 h des 20 publications de crédit de marge, sans jamais toucher au reste, le maximum rétrospectif est **56,184 % H+1 et 54,843 % J+1**. Sont corrigeables seulement 206 des 480 origines horaires actives, et 6 des 20 jours. Une borne plus généreuse, donnant à chaque origine le poids maximal de la classe minoritaire et supposant chaque prédiction erronée, plafonne à 56,842 % et 55,707 %. Atteindre 60 % demanderait au moins 1 825 corrections H+1 et 93 J+1 de ce poids, alors que le masque ne contient que 480 et 20 origines.

Ce calcul ne prédit rien : il écarte de réoptimiser le signe ou l’amplitude d’une correction **restreinte à ce masque**. Il n’écarte pas un usage lent et causal entre publications. Dans le [pilote](../20261210_world_z1_fixed_pulse/REPORT.md), la précision équilibrée globale et l’intervalle indicatif ont des unités différentes : le bootstrap porte sur la moyenne des changements d’**exactitude ordinaire par annonce**, non sur la précision équilibrée globale.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_z1_pulse_ceiling.py) · [Métriques](metrics.json). Deux relectures identiques, aucun fit ni accès à la réserve ; aucun cas publié.
