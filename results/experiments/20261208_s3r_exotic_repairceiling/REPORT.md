# H1-681 REPAIRCEILING : huit nouveaux candidats ne donnent pas assez de corrections distinctes

Ensemble fixé par numéros, pas par résultats : H1-670, 672, 673, 676, 677, 678, 679 et 680, et CUT. Chaque bras est le candidat prévu au protocole, jamais le meilleur témoin choisi après coup. Les 43 800 origines, labels, seuils et CUT concordent à l'octet.

| Bras | Direction H+1 équilibrée | Brier | Corrections / dégradations face à CUT |
|---|---:|---:|---:|
| Moyenne des neuf probabilités | 55,675 % | 0,245581 | 231 / 250 |
| Vote des huit, égalité à CUT | 55,697 % | 0,245578 | 136 / 144 |
| CUT intact | 55,714 % | 0,245642 | — |

L'union des réparations contient **1 371 erreurs différentes** de CUT. Une sélection parfaite après coup ne dépasserait pas **58,850 %** sur ce lot, soit encore 1,150 point sous l'objectif (les années sont hétérogènes). Ce n'est pas une prévision, ni un plafond des autres familles ou de futurs modèles. Les deux fusions améliorent descriptivement Brier, mais pas la direction. La moyenne est à −0,039 point de CUT, IC 95 % apparié [−0,132 ; +0,059]. Les réparations propres les plus nombreuses viennent de RANDOMWIDTH (233), de SEAMPHASE (141) et de SUCCESSORQUOTIENT (118), sans en faire des modèles directionnels gagnants. Les futures familles doivent apporter des corrections moins redondantes avant d'optimiser le mélange.

[Protocole avant analyse](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/repairceiling_h1.py). Régénérer les huit archives locales depuis leurs rapports, puis `python research/token_grammar/repairceiling_h1.py exotic681/a`. Fixtures de réparations disjointes et adverses, deux replays privés exacts. IC mensuels par 2 000 tirages, hachages des archives dans les métriques. G1/G2/CX96 non rejoués, CUT apparié. Aucun accès aux réserves ni marchés.
