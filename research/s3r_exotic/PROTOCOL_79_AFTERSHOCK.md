# H1-79 · AFTERSHOCK

Hypothèse : la part de volume suivant un choc de prix est plus informative que l'ordre du volume dans l'heure entière. Contrairement à KNOT, le volume ne choisit pas le choc; CUT reste figé.

Même BTC/USD Bitstamp H1/M1 et 43 800 origines, cinq plis 2017–21, embargo 20 h, Ridge et seuil H1 inchangés. Pour les derniers 10,20,40 rendements M1, retenir comme CUT le dernier maximum d'amplitude absolue parmi les retours permettant au moins trois suivants. Utiliser uniquement les minutes closes et leur volume à la fin de chaque retour. Neutraliser fenêtre sans choc non nul ou volume total nul; grille M1 incomplète ou incompatibilité H1 neutralise tout le bloc, sans exclure d'origine.

Pour chaque largeur, trois champs: part du volume strictement après le choc, part strictement après et de même signe que le choc, part strictement après et de signe opposé. Dénominateur volume intégral de la fenêtre. Primaire neuf champs plus masque de grille ajoutés à CUT, frugal une part totale de 20 minutes plus masque. Témoins égaux: déplacer le volume de 7 minutes dans la fenêtre fermée de 59 observations, ou appliquer une permutation fixe de graine 20261206 sur les 59 observations; pour chaque taille le dénominateur est recalculé. Aucun prix ni frontière ne change. Constante, ORBIT+heure, PIVOT repères; références historiques G1/G2/CX96 documentées dans BRIDGE.

BA et Brier, 2 000 tirages mensuels appariés, graine 20261206, borne corrigée 0,05/3 >0 et gain sur 4 années contre CUT, rotation et permutation. Fixtures de frontière, échelle et valeurs futures, lacune, plus deux replays identiques. Aucun jeu réservé, aucun ordre, aucun GPU.
