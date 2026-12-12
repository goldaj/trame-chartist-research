# VALID : l'ordre dépasse 32 témoins, toujours pas TWIN

Rejeu des 1 826 mêmes jours ; 32 swaps distincts par date préservent les deux sommes, modifient 743 à 811 vecteurs par graine (40,69 à 44,41 %). La première graine reproduit 51,801 %. Les 32 témoins vont de **51,708 à 53,886 %** (médiane 52,958 %, quantiles 10–90 % 52,369–53,562 %).

Le vrai ordre est à **54,225 %**, au-dessus de 32/32 témoins, mais reste en dessous de **TWIN 54,521 %**. Le résultat face au témoin n'est donc pas propre à la graine initiale. Il ne démontre ni amélioration du repère, ni p-value (pas d'échangeabilité marché établie), ni validation indépendante. Ne pas empiler d'autres variantes hebdomadaires sur ce même lot. Aucune réserve ni données individuelles.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, avec les modules TWIN et métriques du [test d'ordre parent](../20261212_d1_weekly_chord_order_witness/REPORT.md). Les assertions reproduisent le témoin 0 et les scores bruts du repère et de la suite ordonnée.
