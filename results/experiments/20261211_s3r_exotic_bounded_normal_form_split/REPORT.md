# H1-1187 · Formes normales ambiguës

Une séquence se simplifie en fusionnant deux lettres adjacentes quand leur somme tient dans l’alphabet ±1, ±2, zéro étant effacé. On coupe dès que deux formes terminales différentes deviennent possibles après une réduction auparavant non ambiguë. La frontière concerne 21 801 des 43 800 origines, contre 33 680 mots sur les 65 536 synthétiques.

Le token complet donne **55,665 % contre CUT 55,714 %**, −0,049 point (IC apparié [−0,123 ; +0,031] point). Durée seule et ambiguïté sans le garde donnent 55,681 %, histogramme 55,720 %. Correction limitée aux clôtures 55,732 %, et TRAIN court 55,738 % ; ajout de 2012 retombe à 55,384 %. Ces écarts ne démontrent pas un gain. L'ordre inversé atteint 55,675 %, le témoin volume 55,729 %.

Code `research/token_grammar/bounded_normal_form_split_h1_1187.py`, deux calculs CPU identiques jusqu’aux sorties par cas conservées en privé. Trois fenêtres TRAIN, mêmes origines pré-2022, réserve 2022–26 fermée.