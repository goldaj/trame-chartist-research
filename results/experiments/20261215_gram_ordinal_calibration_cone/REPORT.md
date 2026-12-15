# GRAM — certifier un mouvement passé sans fixer les amplitudes

Sur 117 649 mots, 109 188 ont trois pas actifs au moins et les deux signes. En fin de mot, **89 352** ont un signe invariant à tout étalonnage ordinal croissant des trois rangs, **3 210** sont exactement nuls et **16 626** restent ambigus. Parmi les mots ambigus, 15 066 ont pourtant une majorité de signe non nulle et 10 596 un déplacement linéaire 1/2/3 non nul. À l’inverse, 17 100 cas certifiables ont une majorité à égalité. L’information est donc différente du simple vote ou d’une amplitude arbitraire.

Pourquoi : avec une amplitude croissante écrite comme somme d’incréments positifs, le déplacement s’écrit comme somme des trois soldes « rang au moins k » pondérés par ces incréments. Des soldes de même signe suffisent. En signes mélangés, donner presque tout le poids à l’un ou à l’autre solde construit deux remappages admissibles de signes opposés. Les trois calibrations adverses à incrément 20 matérialisent ces collisions sur tout le lot.

103 446 mots émettent un préfixe certifié, dont 94 402 avant le dernier pas. Le signe certifié **sur le mot complet devient opposé** dans **13 588** cas, environ 13,1 % des émissions. Exemple : `−3,−3,−2,+3,+3,+3` certifie négatif au pas 4 puis positif au pas 6. Le certificat est immuable sur son préfixe, pas sur le futur. Ce serait un contrôle futur de robustesse au codage, **pas** un prédicteur seul. Il suppose aussi un poids commun par rang ; de simples fourchettes avec valeurs pouvant varier à l’intérieur d’un rang demandent un autre calcul.

Inversion et invariance au suffixe testées. [Protocole](PROTOCOL.md), [comptes](metrics.json), `python check.py`. Aucun marché ni score prédictif.
