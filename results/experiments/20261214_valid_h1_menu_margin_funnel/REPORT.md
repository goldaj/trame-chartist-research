# VALID : le menu horaire ne peut toucher que les faibles marges de CUT

Les trois bras ne changent **aucune** direction lorsque l’écart entre probabilité CUT et seuil atteint 1,98 point ou plus (premier quintile du TRAIN, seuil gelé). En 2021, **3 260 erreurs sur 4 044 (80,6 %)** sont hors de portée pour cette seule raison. Dans la marge basse, 298 heures ont une variante opposée ; 126 sur les 784 erreurs de cette zone deviennent réparables. La portée du menu n’est donc pas l’ensemble des erreurs que CUT pourrait faire.

| Année | Basculements dans les marges faibles | Basculements ailleurs | Gain idéal du menu | Témoin qui conserve aussi la classe de marge (médiane) |
|---|---:|---:|---:|---:|
| 2020 | 285 | 0 | +1,539 pt | +1,526 pt |
| 2021 | 298 | 0 | +1,435 pt | +1,630 pt |

P5–95 du témoin : +1,380 à +1,673 pt en 2020 et +1,484 à +1,778 en 2021. Le petit avantage apparent de 2020 au témoin simple s’explique en grande partie par le voisinage du seuil ; il ne valide pas le ciblage. Pour dépasser ce plafond, ne pas augmenter arbitrairement l’amplitude des corrections : chercher un signal indépendant utilisable aussi quand CUT s’écarte du seuil et mesurer les dégâts. Rejouer avec le même jeu d'arguments que [le menu précédent](../20261214_valid_h1_orthogonal_recent_menu/REPORT.md). Aucun routeur ajusté, réserve fermée.