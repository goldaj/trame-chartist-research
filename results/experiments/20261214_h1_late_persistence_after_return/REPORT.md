# H+1 · Un retour suivi d’un séjour en bande n’améliore pas CUT de façon robuste

WARM 2020 : 762 cas. MONITOR 2021 : 1 090 heures où l’on observe dix minutes avant et après le retour, sur 8 759 origines. La bande contient **55,11 %** des minutes suivantes contre **5,59 %** des précédentes ; une partie est mécanique, puisque l’instant du premier retour est imposé. Ce contraste n’est pas une preuve directionnelle.

Après-retour **53,839 %** vs **53,813 % CUT** et **53,839 %** pour les seules valeurs finales/extrema. Le retour seul fait 53,760 %, le contrôle dix minutes avant 53,792 %. L’après-retour change 23 décisions vs retour seul ; 79 réparations et 75 nuisances vs CUT. Borne inférieure 95 % **−0,236 point** et Brier détérioré (0,248441 vs 0,248218). Aucun modèle retenu.

Rejouer `python run.py CUT_NPZ DOSSIER_BITSTAMP`. Minutes Bitstamp épinglées au code, une heure de marge, même masque pour les quatre bras, fenêtres pré/post distinctes mais pas échangeables par construction. Aucun accès à la réserve 2022–26.
