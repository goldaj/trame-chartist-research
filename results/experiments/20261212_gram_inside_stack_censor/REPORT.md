# Une mémoire plus longue peut éteindre un franchissement, pas l'inverser
L'ancêtre lu avec plus d'historique contient celui vu avec seulement deux plages. Une clôture au-dessus de l'ancêtre long est aussi au-dessus du court ; sous l'ancêtre long, elle est aussi sous le court. L'inclusion suffit à prouver la relation, l'énumération la vérifie.

Sur 823 543 cas artificiels, 268 912 franchissements sont visibles à mémoire courte et **686 (0,255 %)** disparaissent à mémoire longue. Aucun sens inversé. Parmi les 112 signatures courtes qui indiquent une sortie, 2 ne permettent pas de conclure sans antécédent. Exemple : deux dernières plages [1,5] puis [2,4] et clôture à 6. La sortie est certaine si [1,5] est l'ancêtre ; elle est nulle si [0,6] la contient.

Ne pas supposer que cette fréquence artificielle s'applique au marché. Un parseur à mémoire limitée peut coder « sortie courte, sortie d'ancêtre inconnue », sans antidater une confirmation ou confondre l'univers fermé d'une fenêtre avec toute la trajectoire observée. Le [pilote H+1](../20261212_h1_inside_ladder_breakout/REPORT.md) ne retient pas de gain directionnel. Ici : aucun cours, aucun fit, commande `python check.py`.
