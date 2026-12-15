# GRAM — Meilleure amplitude par sens ne veut pas dire meilleure amplitude globale

Même quand le modèle de sens est exact, **140/972** comparaisons de têtes inversent le classement entre Brier conditionnel et Brier marginal. Avec un modèle de sens biaisé : **444/1 944**. Ces proportions décrivent une grille arbitraire, pas une fréquence observée sur Bitcoin.

**Exemple exact.** Hausse probable à 25 %, grande amplitude probable à 20 % dans les deux sens. La tête A prédit 20 % si baisse et 80 % si hausse ; la tête B 50 % si baisse et 20 % si hausse. B fait moins d’erreur au score conditionnel (excès de Brier de 0,0675 plutôt que 0,0900). Mais le mélange produit 35 % pour A et 42,5 % pour B ; A est plus proche du vrai 20 % et gagne au score marginal. On n’a changé ni le modèle de sens ni les vraies réponses.

Pour une prévision d’amplitude qu’on utilise sans connaître la direction, mesurer le **mélange marginal**. Pour le prochain token complet, mesurer séparément l'exactitude et la qualité de la distribution jointe ; on ne peut pas inférer l'une de l'autre. Ce contrôle justifie le rejeu marginal du [pilote H+1](../20261215_h1_amplitude_cdf_context/REPORT.md), indépendamment du [test J+1](../20261215_d1_amplitude_marginal_five_levels/REPORT.md). Aucun score BTC. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
