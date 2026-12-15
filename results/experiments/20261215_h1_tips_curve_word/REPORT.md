# BTC H+1 — Le mot de courbe TIPS ne se transfère pas

Sur 8 760 heures par année : **56,87 % en 2019 et 56,45 % en 2020**, contre **57,28 % / 56,82 % CUT**. Le témoin à deux lettres permutées reste devant (57,05 % / 56,49 %). IC95 mensuel du mot vs CUT : [−0,88 ; −0,002] puis [−0,84 ; +0,18] points en exploration ; pas de gain. Bien que 17 520 heures soient évaluées, il n'y a que 251 et 252 éditions respectivement ; on garde la distinction. Ajustement sur 17 519 heures TRAIN. La disponibilité est bornée par un retard de sept jours, pas un horodatage de réception.

Rejeu : `python check.py CHECK_D1 TREASURY_REAL_CURVE_CSV CUT_NPZ` à un fil. Toutes les bras utilisent mêmes dates, mêmes cibles, même référence et même seuil.