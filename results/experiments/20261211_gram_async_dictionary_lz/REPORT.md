# GRAM · Les deux dictionnaires ferment, le dictionnaire joint attend

Trois lecteurs causaux style LZ78, à dictionnaires vides au départ du bloc : signe binaire, force binaire, lettre conjointe. Chacun allonge son préfixe ouvert et émet au premier mot qu’il n’a pas déjà émis ; une fin incomplète reste ouverte. À partir de quatre lettres, fermer le mot externe lorsque **les deux projections émettent à la même date, mais avec des longueurs différentes, et que le joint n’émet pas**. Conserver instant, longueurs, et ancienneté déjà écoulée du joint, jamais sa longueur future. On oppose l’articulation des niveaux à la sophistication du modèle.

Fixture : 1·2·0·0 et 2·1·1·0 donnent les mêmes deux calendriers projetés et les mêmes longueurs (signe 1,1,0,2 ; force 1,0,2,1). Le premier ferme à quatre, le second non, parce que leurs dictionnaires joints diffèrent. Le suffixe après la fermeture ne change pas celle-ci.

Exhaustif indépendant JS sur 65 536 mots : **11 368** ferment ; 35 584 si on ignore le joint, 23 560 si on autorise égalité des longueurs. Par longueur : 4 096 à 4, 5 376 à 6, 352 à 7, 1 544 à 8. Pilote futur : durée et histogramme, suppression de chacune des gardes, phase des deux bits mélangée, joint seul, comparer sur cohortes communes. Pas de BTC ni fit ni compteur modifié. [Fixture Python](../../../research/trame_parallel/gram_async_dictionary_lz.py).
