# D1-1178 · Taille et durée du MLP à J+1

Port de la matrice H1-1279 à représentation fixe de D1-1165, basée sur 72 bougies H1 (3 jours UTC), pas une expérimentation M1 à J+1. Fenêtre jusqu’à t−2 jours, exactitude sur minuit et DST, 1 826 jours communs, TRAIN 2013–16 et embargo 20 jours. MLP tanh, 8/32 neurones, 8/32 passes, graine 20261211, Adam .002, minibatch quotidien 128, L2=1, aucun arrêt anticipé, normalisation/clamp ±4 TRAIN seulement. Correction centrée poids .5 sur TWIN. Comparer les quatre cases au linéaire et deux représentations témoins, sans choix postérieur.

Deux relectures CPU mono-fil, plafond 60 s chacune, intervalle mensuel apparié, réserve fermée. Pas de nouvelle grammaire canonique.
