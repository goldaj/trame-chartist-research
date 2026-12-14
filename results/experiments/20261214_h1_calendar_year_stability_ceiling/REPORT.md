# H+1 — L’oracle calendaire tombe à 56,005 % avec stabilité annuelle

Sur les mêmes 43 800 origines, CUT reste à **55,714 %**. Dans l’oracle sans contrainte, le calendrier le plus fin montait à **69,932 %**. Ses 9 936 cellules n’offrent aucune paire d’exemples au moins dans chacune des cinq années. Même en acceptant un cas par an, l’accord des cinq années divise le gain de l’oracle fin : **57,289 %** seulement, sous le maximum des calendriers tournés **57,347 %**. À deux cas minimum, il ne change plus rien.

Sur les 2 016 cellules intermédiaires, toutes ont au moins deux cas par an, mais seulement **16** sont profitables dans chaque année, contre **605** utiles lorsque les cinq années sont mélangées. Le plafond de ce scénario rétrospectif est **56,005 %**, sous le meilleur témoin **56,095 %**. Les rotations sont descriptives, pas un test de permutation exact. Le scénario peut éliminer de vraies corrections spécialisées à certains régimes : ce n'est pas une borne universelle.

Contrainte fondée sur l’année de clôture cible afin de garder cinq années complètes ; les champs calendaires sont ceux de l’origine. Aucun fit ni prédiction nouvelle ; cible réservée non consultée. Gel `a05e61abf5da86d58754ff50db0e0bf7e0b194f6`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py CHEMIN_PRÉVISIONS_CUT_GELÉES` ; jeu d’entrée non publié.
