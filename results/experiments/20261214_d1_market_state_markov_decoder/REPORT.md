# À J+1, 60,064 % sur 148 jours pour les fréquences séparées, pas pour Markov

Sur les **148 jours appariés**, les fréquences sans ordre BTC et ETH **séparées** donnent **60,064 %** contre **59,324 % BTC seul** et **58,100 % TWIN**. C’est **30 corrections pour 27 nouvelles erreurs** face à TWIN. Sur les **183 jours du semestre entier**, en gardant TWIN aux 35 dates sans fenêtre appariée, le score est **56,304 %**, contre **54,809 %** pour TWIN. Donc **60 % dépassé seulement sur le sous-lot**, pas l’objectif global ni la confirmation indépendante.

La fréquence des états joints fait **48,493 %**, Markov ordonné **47,105 %**, et Markov permuté **51,954 %**. Seuls **6/9 états** et **20/81 transitions** apparaissent dans le TRAIN ; le mécanisme de chaîne ne fournit pas le gain. Le Brier des fréquences séparées (.24302) bat le BTC seul (.24846) sur ce lot, sans être une preuve de généralisation.

174 jours pour le fit (premier semestre, purge à la frontière), 148 pour le test, trois fixtures UTC passées, aucune période réservée ouverte. Aucun paramètre ajusté sur ce lot. **[Candidat gelé](FREEZE.md)** avant toute confirmation ; prochaines étapes : quantifier l'incertitude et dissocier choix de la couverture, avantage ETH et transfert indépendant sans consulter la réserve. [Code](replay.py) · [Métriques et empreintes](metrics.json).
