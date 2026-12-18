# BTC H+1 — grammaire des relations entre blocs de douze minutes

**Protocole avant score.** Sur les mêmes origines BTC Bitstamp que CUT, former cinq blocs consécutifs de six incréments logarithmiques de deux minutes dans la dernière heure close. Normaliser les résumés par la somme des variations absolues de l’heure, avec un plancher de 1e-12. Pour chaque bloc, prendre rendement signé, variation totale et différence entre le rendement des trois premiers incréments et celui des trois derniers. 

- **Témoin statique :** les 15 champs du bloc ordonnés par rendement de bloc croissant, tri stable ; plus rendement et variation de l’heure. Les positions dans l’heure ne sont pas incluses.
- **Grammaire ordonnée :** ajouter les comparaisons de rendement et de variation totale de chaque bloc avec son prédécesseur (signe de la différence, zéro en cas d’égalité), et les cinq signes de la différence première moitié moins seconde moitié dans l’ordre réel.
- **Témoins d’ordre :** même calcul sur blocs inversés et sur une permutation indépendante par origine, tirée avec `np.random.default_rng(28711)`, en conservant l’ordre interne et le témoin statique.
- **Référence :** décision gelée CUT. Toutes variantes ajustées par correction logistique des log-cotes de CUT, normalisation TRAIN, pénalité ridge 0,003 (demi-coefficient dans la perte ; intercept non pénalisé). Aucun autre réglage.
- **Cohortes :** TRAIN 2017–19, MONITOR 2020–21. Reprendre uniquement les fichiers Bitstamp 2017–21 et la banque H1 du précédent test de corde. Aligner la même grille et revérifier tous les labels directement sur les clôtures ; 17 520 origines de MONITOR attendues. Refuser toute dérive de cohorte. Réserve 2022–26 fermée.
- **Évaluation :** balanced accuracy agrégée/par année, flips, réparations, dégradations ; borne unilatérale 95 % par bootstrap de blocs calendaires UTC non chevauchants de sept jours, 2 000 tirages, graine 28712 ; deux minutes CPU maximum. Critère exploratoire : battre CUT et tous les témoins sur les deux années, et obtenir une borne strictement positive versus CUT en agrégé. Une éventuelle confirmation demanderait un test indépendant.

Ce test isole les relations entre blocs par rapport au même contenu non ordonné. Il ne teste ni une exécution réelle ni un gain de trading.
