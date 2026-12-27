# Protocole préenregistré — grammaires génératives conditionnelles à la classe

Hypothèse : plutôt que mémoriser le mot entier (256 possibilités sur huit signes), factoriser sa vraisemblance selon la direction suivante permet de partager des observations entre mots. Comparer à l'ablation de l'ordre et au témoin à un signe. Cette étude ne modifie aucun modèle de production.

Données : CSV BTC/USD Bitstamp, blob a8f2da91cb00fce75117ba5bf000384f240abd56, commit 17f987a290a2470940c07cc83e5f6fa05072f56a ; exclusivement lignes 1 à 3654, FNV1a64 8bc16902c74ab2e0. Huit signes close-to-close jusqu'à t, cible signe clôture t+1. Toutes fenêtres avec même support et entraînement croissant sur les dates strictement antérieures à la première cible d'évaluation. Six fenêtres prédéfinies : 2015, 2016, 2017, 2018, 2019, 2020–21. Aucune lecture 2022–26.

Six bras :
- LAST : KT de la classe conditionnée au dernier signe, décision par probabilité supérieure à la prévalence TRAIN ;
- WORD : rapport de vraisemblance de l'ensemble du mot (lissage Dirichlet 1/2 par 256 modalités) ;
- BAG : histogramme du nombre de signes positifs (Dirichlet 1/2 sur 9) ;
- POSITION : Bernoulli conditionnelle à la classe séparée à chacune des huit positions, sans transitions ;
- MARKOV : premier signe puis sept transitions, tables partagées par position pour chaque classe ;
- MARKOV-REVERSE : même factorisation avec mot inversé et apprentissage distinct, contrôle de l'orientation. (L'inversion ne doit pas être interprétée comme tâche future.)
Tous les rapports de vraisemblance utilisent priors de classes égaux pour décision BA, pas de réajustement en test, aucun seuil optimisé. Le signe LAST doit être centré sur sa prévalence TRAIN. Les deux Markov peuvent être proches structurellement : relever les identités de décision et ne pas les compter comme découvertes. Test synthétique exhaustif : somme des probabilités d'un mot pour chaque classe 1 pour chaque modèle génératif ; inversion de la direction d'un jeu construit inverse le log-likelihood en échangeant les tables. Contrôles de causalité par construction, pas de recalibration. Rapporter BA, différences, réparations, dommages, masse des différences, borne appariée 5% bootstrap circulaire 30 jours/1000 rééchantillonnages/graines fixes. Deux exécutions identiques. Les six fenêtres sont exploratoires réutilisées ; aucun résultat n'établit un gain prospectif ni 60% confirmé. TWIN historique non apparié. Publier agrégats, pas de données brutes, ni prédictions par date. Pas de retuning après la lecture.
