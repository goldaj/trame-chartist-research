# VALID · Le placebo doit respecter la proximité du seuil
Dans YOUNG-SQUARE, les témoins à l'ordre inversé gagnent **+0,057 point H+1** et **+0,254 point J+1** en brut. Redistribuer les changements par mois, phase et direction du repère ne place aucune des 199 simulations horaires aussi haut. Mais la simulation est biaisée : le gain médian d'un placebo horaire est **−0,190 point**, parce qu'il peut retourner des décisions loin du seuil.

En imposant aussi des plages de distance au seuil, le placebo horaire se recentre près de zéro (**+0,002 point**) et **21/199** simulations égalent ou dépassent le résultat. À J+1, on passe de **37/199** à **62/199**. Ce sont des témoins descriptifs sur des bras remarqués après lecture des résultats, pas des p-valeurs globales. Pas de gain établi de l'ordre renversé ; il faut préserver les marges du repère dans les futurs tests placebo.

Deux lectures identiques des sorties gelées ; aucune réserve, ni fit, ni prévision publiée. Rejouer depuis la racine : `python research/trame_parallel/valid_young_reversal.py NPZ_H1_967 NPZ_D1_879` et la variante `research/trame_parallel/valid_young_reversal_margin.py`.
