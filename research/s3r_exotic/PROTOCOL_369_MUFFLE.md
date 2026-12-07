# H1-369 MUFFLE — contractions actives à la minute

Transférer sans remise en concurrence de seuils la grammaire D1-288 sur les 24 bougies M1 closes jusqu'à t−2 minutes au moment de la prévision H1 à t. Deux demi-fenêtres de douze minutes, mêmes deux champs par demi-fenêtre : part des contractions à volume supérieur à la médiane et signe de la réponse suivante, normalisé par onze. Les médianes de |corps|/range et de volume filtrent les 24 minutes à l'origine. Témoins compression seule et roulis de trois minutes du volume par bloc, sans changer l'ordre des corps. Réutiliser la fixture D1 et la source minute épinglée, exclure tout trou et contrôler les extrémités.

CUT, 43 800 origines, fit mensuel résiduel, min. 720 TRAIN, embargo de vingt heures, repère exact ailleurs. BA, Brier, différences mensuelles appariées, borne corrigée >0 exigée contre les trois contrôles. Deux relectures CPU exactes ; aucune réserve ouverte, aucun nouveau corpus ou ordre, aucun cas détaillé publié.
