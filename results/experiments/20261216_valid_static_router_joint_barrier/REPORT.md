# VALID — Les mélanges fixes n’effacent pas le compromis BA / Brier

Ce contrôle traite une **loterie** à poids constants entre les décisions complètes de 15 variantes en ligne et leurs références. En espérance, ses gains de précision équilibrée (BA) et de Brier sont des moyennes pondérées des gains des bras, sur même support et mêmes poids par classe. Cela ne vaut pas pour une moyenne de probabilités à laquelle on applique un seuil, ni pour un routage conditionnel.

- **H+1 en 2021 :** seul le bras de pondération égale améliore le Brier parmi les variantes, de seulement 0,00000109, en perdant 0,184 point de BA. Le meilleur bras de direction gagne 0,082 point et dégrade le Brier. Pour tous les bras hors référence, **ΔBA + 2 000 × ΔBrier est négatif**, au mieux -0.05258 point, car ΔBrier mesure ici la baisse de perte. Une moyenne pondérée de ces valeurs ne peut donc pas produire à la fois un gain de BA et un Brier non dégradé.
- **J+1 en 2021 :** aucun bras ne gagne de BA. Une loterie fixe ne peut gagner en espérance, même sans exiger d’amélioration du Brier.

La référence peut toujours atteindre zéro sur le certificat. Le meilleur score d’une loterie particulière peut fluctuer par tirage : le résultat porte sur l’espérance, pas sur une réalisation ni sur une preuve statistique. Il fournit un motif pour écarter ce type de mélange statique et mettre l’effort sur les conditions où changer d’algorithme ou sur une information indépendante. Aucun nouveau backtest, pas de réserve ouverte.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json) · [Matrice parent](../20261216_valid_recent_feedback_replication_gate/metrics.json).
