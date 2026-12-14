# H+1 : un expert indépendant touche les erreurs que les petits correcteurs ne peuvent pas atteindre

En 2021, TRAIN 2017–19, l’arbre change **2 438 décisions** là où CUT est à au moins 1,98 point de son seuil. Parmi elles **1 155 réparations possibles**, mais **1 283 nouvelles erreurs** si l’on suit cet arbre à chaque désaccord. Il ouvre donc des choix jusque-là hors de portée du [menu de petits correcteurs](../20261214_valid_h1_menu_margin_funnel/REPORT.md), sans donner de règle fiable pour les choisir. « Possibles » décrit un oracle qui connaît l'issue ; l'arbre déployé seul ferait moins bien que CUT.

| TRAIN → lot | Cas | CUT | Arbre avec âge des extrêmes | Borne basse appariée de l'écart |
|---|---:|---:|---:|---:|
| 2017–19 → 2020 | 8 760 | 56,819 % | 51,422 % | −6,141 pt |
| 2017–19 → 2021 | 8 759 | 53,813 % | 52,358 % | −2,308 pt |
| 2020 → 2021 | 8 759 | 53,813 % | 52,140 % | −2,650 pt |

Les directions sont identiques avec l’arbre à position seule. Aucun apport directionnel propre aux âges n’est observé. Renverser ces âges est surtout un recodage monotone, sauf égalités : ce témoin n’est pas à lui seul un test fort de l’ordre. Le prochain diagnostic utile est la comparaison de la couverture contre une activation de même cadence, pas une promotion de cet arbre. Rejouer `python check.py <archive Kraken XBT/USD H1 pré-2022> <sorties gelées CUT>`, empreintes dans le code. Pas de réserve ni décision réelle.