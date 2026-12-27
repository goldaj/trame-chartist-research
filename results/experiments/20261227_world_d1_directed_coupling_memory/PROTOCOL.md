# Protocole — couplage directionnel inter-actifs à mémoire locale

Question : les relations entre le signe passé d'un autre actif et le prochain signe de la cible ont-elles un régime local exploitable, plutôt qu'un graphe statique ? Le test ne doit pas confondre corrélation contemporaine et avance prédictive.

Données : quatre historiques Bitstamp BTC/USD, ETH/USD, XRP/USD, LTC/USD, années 2018–21 déjà qualifiées, hashes épinglés dans le lecteur de 20261227_d1_shared_dialect_transport. Aucun Binance Vision, aucun corpus après 2021. Même calendrier contigu, exclure toute origine où un volume non positif apparaît du jour t−38 au jour t inclus (39 jours, y compris clôture qui définit le premier signe du témoin retardé). Origine t = fin du jour t, cible signe du close t+1. Tous les autres actifs sont connus par convention avec un jour de retard, signal s_other(t−1). Pour calculer les 28 couples de mise à jour, les cibles observées doivent être terminées au plus tard t−1 : couples (s_other(u−2), s_target(u)), u=t−28...t−1. Les cibles déjà réglées en test ne peuvent influencer qu'une prévision ultérieure. Aucun ajustement d'hyperparamètre en monitoring. Un décalage d'un jour n'est pas preuve de reçu historique ; étude exploratoire des prix archivés.

Pour chacune des quatre cibles, sept bras :
1 LAST : KT du signe local à t, décision centrée prior TRAIN.
2 EQUAL : LAST + signe de la somme des 3 autres signes décalés (chaque signe ±1).
3 STATIC : même état mais poids de corrélation de Pearson entre les couples du TRAIN uniquement ; si variance nulle poids zéro.
4 ROLL : poids basés sur les 28 couples strictement réglés ; score signe de somme pondérée ; aucune estimation sur t+1.
5 STALE : mêmes 28 couples terminés sept jours plus tôt (u=t−35...t−8) avec même autre signal t−1.
6 UNWEIGHTED : signe somme roll avec les poids remplacés par leurs signes (ne conserve que sens du lien), sans magnitude.
7 FLIP-WEIGHTS : permuter cycliquement les trois poids ROLL, sans modifier la série de chaque actif.
Pour chaque état discret (signe local, signe du résultat du vote −/0/+), table de probabilités KT issue de TRAIN, support min 20, repli sur la table LAST si sous-support. EQUAL et STATIC distincts de ROLL même règle de décision. Centrer toutes les décisions selon prévalence TRAIN de la cible, pas de réentraînement de table ni de seuil. TRAIN avant 01-01-2020, MONITOR 2020/21. Conserver même support, pas d'abstention. Vérifier la causalité par fixture d'altération suffixe, variance zéro, égalité d'ordre dates, et alignement exact avec le passé. Deux exécutions CPU monothread à l'identique, plafond 60 secondes. Bootstrap circulaire 30 jours, 1000 tirages à graine fixe sur différences BA. Publier réparations et dégradations, décisions distinctes de LAST et entre ROLL et témoins. 28 ajustements/replays exploratoires. Succès exploratoire seulement si ROLL améliore LAST, EQUAL, STATIC, STALE et permutation en transport ; TWIN historique non apparié. Aucune réserve ni promotion, aucune rentabilité extrapolée.

Correction avant tout calcul : le premier signe du témoin STALE utilise la clôture t−38. Le contrôle de volumes doit donc couvrir 39 jours, pas 35. Tous les bras utilisent ce même support.
