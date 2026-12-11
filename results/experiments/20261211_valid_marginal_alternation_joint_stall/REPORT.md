# VALID · Le blocage conjoint est un rattrapage de la paire en retard

[GRAM](../20261211_gram_marginal_alternation_joint_stall/REPORT.md). Calcul indépendant des sous-suites maximales par récurrence d'indice. Accord avec le calcul des projections sur tous les mots de longueur huit. Les deux maxima marginaux augmentent exactement si les deux dernières lettres sont complémentaires. La paire correspondante gagne une unité ; le maximum conjoint reste fixe **ssi** cette paire avait un retard strict avant le dernier pas. La coupe est donc un témoin de retard des paires et non une troisième mesure indépendante.

16 368 fermetures ; 11 648 (71,16 %) rattrapent exactement le leader, 4 720 gardent un retard. Suivre la première paire complémentaire seule reproduit l'instant dans 10 480 cas (64,03 %), pas tous. Comparer ce témoin, le retard avant fermeture, et la durée sur même masque ; aucun fit marché. Deux exécutions identiques.

[Code](../../../research/trame_parallel/valid_marginal_alternation_joint_stall.py) · [Métriques](metrics.json).
