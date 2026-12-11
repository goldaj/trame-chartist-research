# GRAM · trou de composition parmi les alignements maximaux

Sur 16 384 couples de deux voix binaires à sept pas, **492 premières coupes** (3,003 %) : 128 au pas 4, 96 au pas 5, 128 au pas 6, 140 au pas 7. Le calcul exact et l’énumération des sous-séquences concordent sur 97 600 préfixes interrogés ; deux exécutions identiques. Aucun fit ni score BTC.

Positif `0011 / 1100` : les lectures maximales ont longueur 2, compositions 0 ou 2, jamais 1. Négatif `0101 / 1010` : mêmes marges, aucun trou. Renverser simultanément les deux flux change le premier arrêt sur 568 couples ; la valeur à préfixe complet peut conserver la même ambiguïté. Exemple `0011000 / 1100000`, arrêt 4 puis 7 sous inversion.

Le marché peut raréfier davantage l’événement. Garder un témoin de même durée, histogrammes, charge d'alignement sans trou et voix désynchronisée ; l’essai directionnel devra franchir le seuil d’apprentissage préfixé. Rejeu : `node research/trame_parallel/gram_common_subseq_hole.js`.
