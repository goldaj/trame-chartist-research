# J+1 — La rétroaction selon le sens de TWIN ne l’améliore pas

La correction à partir des 90 résultats déjà connus fait **53,376 %** quand elle distingue les deux sens prédits, contre **54,521 % pour TWIN**, **54,063 %** avec la même correction agrégée, et **53,444 %** en utilisant le sens opposé comme contrôle, sur 1 826 jours. Elle corrige 166 erreurs, en introduit 188 ; écart face à TWIN −1,144 point (IC95 % par blocs [−3,088 ; +0,849]). Le Brier légèrement meilleur (0,247510 vs 0,247736) ne traduit pas un meilleur sens. En 2019 seul, le correcteur proposé améliore la BA de 3,856 points, mais perd sur chacun des quatre autres millésimes.

Les 91 premiers jours se replient sur TWIN. La clôture exactement à l'origine est exclue des résultats utilisés ; inverser toutes les étiquettes non disponibles aux cinq dates témoins ne modifie aucune décision de cette date. Aucun hyperparamètre choisi après le test ; rejeu exact, aucune réserve. Ce résultat n'écarte pas un filtre alimenté par une source distincte : le dispositif ne fait que relire ses erreurs passées.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
