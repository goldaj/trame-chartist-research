# GRAM · Le joint Pareto ne nécessite pas de front complet

Sur **597 870 préfixes** pour la grille 3×3 et **299 592** pour la grille 2×2×2, aucune divergence entre le front explicite et un vecteur de records plus un bit. Deux rejeux identiques. Les fermetures restent 82 312 et 56 232 ; tester les records sans le bit donne 260 829 et 142 728 fermetures ; exiger d’abord un record quelconque donne encore 162 064 et 91 650. Les effectifs incluent les mots de longueur 1–2, contrairement au premier essai 3×3.

**Pourquoi.** Un front fini est réduit à un point si et seulement si son vecteur de maxima coordonnée par coordonnée a déjà été observé. Sans nouveau record, ce vecteur ne change pas. S’il était absent, l’observer maintenant est exactement la fermeture historique. Lors d’un record, le nouveau vecteur ne peut pas avoir été vu auparavant : le bit indique alors seulement si la dernière observation est ce nouveau vecteur. Cela vaut aussi au-delà de deux axes, sans conserver les autres points du front.

Exemple : répéter le même point donne une égalité aux records sans fermer. En revanche (0,1), (1,0), (1,1) clôture au troisième point. La règle reste séquentielle, mais n’exploite pas la géométrie des points dominés. Un futur comparatif doit inclure ce témoin exact de complexité O(d) par observation et distinguer un **joint partiel**, qui peut nécessiter plus d’état. Aucun prix, aucun fit, aucun score directionnel, pas de nouvelle grammaire comptée.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/commit/b4f05e0d536b86ce28fc83329c6a8e6beb9d5492) · [Code](../../../research/trame_parallel/gram_pareto_join_state.js). Rejouer : `node research/trame_parallel/gram_pareto_join_state.js`.
