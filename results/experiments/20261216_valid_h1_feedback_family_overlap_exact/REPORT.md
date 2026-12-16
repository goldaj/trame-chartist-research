# VALID — À H+1, 81–84 % des nouvelles réparations n'ont qu'un seul expert

Toujours le même menu A obligatoire (CUT + trois experts retardés), et trois variantes alimentées après clôture. L'intersection exacte a été reconstituée à partir des [agrégats épinglés](../20261216_valid_h1_feedback_oracle_increment/metrics.json), sans rouvrir ni publier les décisions individuelles. Le [code d'origine](../20261216_valid_h1_feedback_oracle_increment/check.py) indexe correctement chaque paire par **l'expert omis**, pas par l'expert retenu.

| Réparations rétrospectives non offertes par A | 2020 | 2021 |
|---|---:|---:|
| M1 seulement | 57 | 93 |
| M5 seulement | 75 | 68 |
| Déplacement seulement | 50 | 36 |
| Exactement deux parmi ces trois | 30 | 38 |
| Les trois | 4 | 7 |
| Total | 216 | 242 |

**182/216 (84,26 %) et 197/242 (81,40 %)** ne sont offertes que par un seul des trois experts. Les trois familles ne sont donc pas des doublons, même si leurs scores autonomes sont proches. Enlever M5 coûte le plus en points d'oracle en 2020 (0,856) ; c'est M1 en 2021 (1,063). Enlever le déplacement coûte encore 0,571 puis 0,411 point : son plus faible apport relatif ne prouve pas qu'on puisse l'ôter à coût nul. Le meilleur sous-menu descriptif, si on doit en garder deux, est celui qui exclut le déplacement sur ces seuls lots ; ceci ne définit ni admissibilité future ni victoire de son vote. Le menu complet reste incapable de couvrir 32,155 % puis 28,723 % de l'erreur pondérée en points de précision équilibrée (complément à 100 % du plafond) ; même avec les réponses, il ne transforme pas les trois branches en solution proche de 100 %.

Méthode : les deux gains pondérés et les nombres agrégés identifient les dénominateurs de classe ; les pertes des paires et les marges identifient les réparations uniques à une tolérance de 1e-8 point. Les sept cellules du diagramme sont alors obtenues par inclusion-exclusion. Solution unique par lot à cette tolérance, pas un intervalle statistique ni un test indépendant. Rejouer : `node check.mjs metrics-du-parent.json`. Aucun nouveau score causal ni accès à la réserve.