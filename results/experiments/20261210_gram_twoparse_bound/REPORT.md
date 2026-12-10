# GRAM · Au moins quatre ambiguïtés pour TWOPARSE
Une lecture strictement positive exige un premier pas +1 et un dernier −1 ; une lecture négative impose l’inverse. Les extrémités sont donc ambiguës. Avec au plus une ambiguïté interne, les deux lectures doivent choisir le même pas à cette position, car la somme interne doit être zéro dans chaque lecture. Toutes les sommes partielles internes coïncident alors. Pour que 1 + S reste positif et −1 + S reste négatif, l’entier S doit rester nul. Les lettres fortes internes rendraient cela impossible. Il faut donc au moins deux ambiguïtés internes, en plus des extrémités. `00−+00` atteint la borne ; `0−−000` ne ferme pas malgré quatre ambiguïtés.

Vérification indépendante sur **29 484 mots** de longueur 4 à 9. À longueur 8, 40/6 561 mots ferment exactement à 8 (et le résultat ne suppose pas que ces mots soient équiprobables sur le marché). Cette contrainte aide à expliquer la faible couverture observée, sans modifier les règles ni entraîner un modèle.

`PYTHONPATH=. python research/trame_parallel/gram_twoparse_bound.py`, deux répétitions identiques.
