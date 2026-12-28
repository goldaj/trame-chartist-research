# Pondérer TRAIN selon stabilité des marques de cible H+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/3230bf1b8cb47aad6830306abdef72c3a8654638/results/experiments/20261228_h1_training_mark_stability_weights/PROTOCOL.md). 20 évaluations, 2 500 fixtures d'invariance affine et bornes, seize SHA exacts, 8 740 TRAIN et deux fenêtres DEV de 1 444 heures. Les étiquettes alternatives sont calculées uniquement en TRAIN, toutes les vraies cibles et dates de DEV inchangées. Accord avec le milieu de l'enveloppe (non bid-ask) au départ : 7 026/8 740, à l'arrivée 7 298/8 740, trois accords 5 404/8 740. Chaque classe conserve son poids total, aucune sélection d'origine.

| Fenêtre | LAST | RICH uniforme | RICH-START | RICH-ARRIVE | RICH-JOINT | RICH-ROT |
|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55.058 % | 54.400 % | 53.064 % | 54.568 % | 53.064 % | 52.548 % |
| 2019NovDec | 56.932 % | 58.065 % | 52.096 % | 58.101 % | 52.096 % | 54.849 % |

Les quatre variantes de LAST pondérées reproduisent exactement LAST dans les deux DEV. RICH uniforme obtient 58,065 % dans la seconde fenêtre (+16 correctes nettes et borne locale +0,210 contre LAST), mais perd 12 bonnes prévisions dans la première. RICH-ARRIVE obtient 58,101 % et +17 nettes contre LAST dans la seconde, borne −0,023 ; **contre le même RICH uniforme seulement +4/+1 nettes** respectivement, bornes −0,558/−0,623. RICH-START et RICH-JOINT ont des décisions indiscernables au niveau des agrégats appariés, le code ne publie pas de parité du vecteur entre ces deux bras ; leur perte est substantielle face à RICH, −17/−86 correctes nettes. ROT également inférieur, donc pondérer ne suffit pas. La distinction marque de départ/arrivée est cruciale et l'amélioration locale appartient principalement au token RICH non pondéré, non à la robustesse des labels. Aucun signal transféré et aucune confirmation. [Mesures](metrics.json), réserve fermée.
