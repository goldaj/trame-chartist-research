# Accélérations ordinales : transport H+1 sans retouche

8 fits, 16 évaluations, 8 749 TRAIN 2018 ; deux fenêtres DEV natives de 1 453 heures chacune. 19 683 fixtures exactes. Seize empreintes SHA-256 des fichiers source vérifiées ; deux replays identiques octet pour octet, SHA-256 métriques `eaad7fe666cfa33aa8d7928f1896e8be1cb4441bb603c3e2cd0af203049b3d20`. [Protocole antérieur](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

| Bras | BA août-sept. | BA nov.-déc. | flips vs LAST | borne vs LAST (points) |
|---|---:|---:|---:|---:|
| LAST | 54,907 | 57,060 | 0/0 | 0,000/0,000 |
| ACC-LAST | 54,907 | 57,060 | 0/0 | 0,000/0,000 |
| ACC-COUNT | 54,907 | 57,060 | 0/0 | 0,000/0,000 |
| ACC-TURN | 54,907 | 57,060 | 0/0 | 0,000/0,000 |
| ACC-JOINT | 54,961 | 56,919 | 7/4 | -0,277/-0,365 |
| REV | 54,553 | 56,597 | 28/29 | -0,898/-1,106 |
| LAG | 55,017 | 56,745 | 53/60 | -0,722/-1,093 |
| SIGN-COUNT | 54,903 | 56,921 | 2/2 | -0,143/-0,284 |

Trois grammaires d'accélération ont exactement les mêmes prévisions directionnelles que LAST sur les 2 906 origines. JOINT diffère du mot REV sur toutes les origines (structure d'imparité décrite en D1) et du retard sur 1 220 puis 1 248, mais ne change que sept puis quatre décisions face à LAST. Respectivement 4 réparations/3 dégradations puis 1/3, borne négative dans les deux fenêtres. La NLL d'ACC-LAST est légèrement meilleure que LAST dans la première fenêtre (0,688181 vs 0,688658), mais pire dans la seconde (0,683955 vs 0,683297). Pas de gain transporté ou d'amélioration directionnelle.

Limites : mêmes paramètres que D1, pas de réoptimisation, deux fenêtres DEV réutilisées, aucun CUT apparié. Données Bitstamp pour recherche non commerciale, aucune donnée brute, poids ni prévision individuelle publiée. Réserve fermée ; ne pas promouvoir.
