# GRAM : déplacer les surprises sans changer la calibration

[Protocole avant essai](PROTOCOL.md) · [Code](check.mjs) : `node check.mjs`.

Les 16 permutations à l'intérieur des cellules phase × réponse passée préservent les quatre histogrammes, les deux tailles de surprise maximales et le Brier exact (257 unités au centième sur huit observations). La masse des deux surprises dans les deux derniers pas change sur **12/16** permutations : zéro pour 4, 9 dixièmes pour 8, 18 dixièmes pour 4. La fixture montre qu'on peut changer la position fine sans changer la calibration, alors que le [témoin du pilote J+1](../20261213_d1_hourly_surprise_placement/REPORT.md) ne garantissait pas cette invariance. Préserver la position dans les phases grossières, pas la position fine, est indispensable pour que le test agisse.

Autorisé comme **témoin** seulement quand toutes les étiquettes horaires utilisées dans la fenêtre sont résolues avant l'origine J+1. Une cellule singleton reste inchangée ; si trop peu de fenêtres sont permutables, déclarer une couverture insuffisante. Ne pas appliquer aux réponses non observées. Fixture qualitative, aucun score marché.