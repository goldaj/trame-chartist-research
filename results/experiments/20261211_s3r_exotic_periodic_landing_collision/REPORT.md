# H1-1186 · Collision périodique de réception

Le token ferme lorsque des réceptions distinctes en temps absolu entrent pour la première fois en conflit si le motif se répète, malgré un délai moyen entier et après un préfixe valide. Sur 65 536 mots synthétiques, 855 ferment. Sur 43 800 origines, 568 ferment. La grammaire donne **55,718 % contre CUT 55,714 %**, soit +0,003 point (IC apparié [−0,088 ; +0,098] point). Durée seule et histogramme atteignent chacun 55,720 % ; correction limitée à ces clôtures 55,712 %. Avec TRAIN court : 55,613 % ; avec 2012 : 55,332 %. Aucun avantage démontré du découpage.

Code `research/trame_parallel/periodic_landing_collision_h1_1186.py`, deux calculs CPU identiques, trois fenêtres TRAIN, mêmes origines pré-2022, aucune sortie individuelle publiée.