# VALID · Deux barrières suffisent pour vérifier le chemin réparé

Pour [GRAM](../20261211_gram_internal_bridge_repair/REPORT.md), soit S la somme cumulée du mot. Supprimer l’intervalle intérieur (i,j] donne une somme nulle si Sⱼ−Sᵢ=Sfinal. Le chemin restant est non négatif si et seulement si le minimum des S jusqu’à i est ≥0 et le minimum des S à partir de j est ≥Sfinal. Cela fournit des contrôles gauche/droite et un calcul exact sans reconstruire chaque mot réparé.

Réénumération JS des 3 830 premières fermetures : coût du chemin reproduit par la seule barrière droite dans 2 338 cas seulement à droite, par la seule gauche dans 1 112 seulement à gauche, par chacune dans 151, par aucune seule dans **229 (5,98 %)**. Le coût simple de neutralité était déjà nul dans 1 200 cas (31,33 %). Le mot d’exemple initial est dans ce dernier groupe.

Comparer aux coûts unilatéraux sur support commun ; l’égalité de coût ne garantit pas la même position de coupe. Le complément dont la cohérence nécessite les deux barrières est minoritaire : rapporter les effectifs et éviter le fit s’ils sont trop bas. [Script Python](../../../research/trame_parallel/valid_bridge_constraints.py). Sans données BTC, fit ni changement de compteur.
