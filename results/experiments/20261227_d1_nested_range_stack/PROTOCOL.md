# Protocole — arbre de bougies emboîtées construit en ligne

Hypothèse : une bougie est un intervalle [low,high]. Empiler les intervalles contenus et fermer les niveaux qui ne contiennent plus l'intervalle courant fournit une syntaxe hiérarchique causale distincte du simple suffixe. Tester si profondeur, durée de l'enveloppe mère et position de la clôture donnent une information directionnelle, sans inférer le premier extrême à l'intérieur d'une bougie. Aucun changement de cible.

CSV BTC/USD Bitstamp strict 2012–21, lignes 1–3654, blob a8f2da91cb00fce75117ba5bf000384f240abd56, SHA commit 17f987a290a2470940c07cc83e5f6fa05072f56a, FNV 8bc16902c74ab2e0. À chaque t, si cadre pile ne contient pas la bougie t, fermer (pop) jusqu'à cadre contenant ou pile vide, puis ajouter t (push). Inclusion non stricte, égalités autorisées. Le plus ancien cadre encore ouvert est la mère, profondeur inclut la bougie t ; âge t−origine mère. Ne pas modifier les états passés à la fermeture d'un cadre. Cible signe close t+1. Tous les bras ont support t≥15, mêmes cibles, six fenêtres 2015–19/2020–21 avec TRAIN antérieur croissant. Aucun accès réserve.

Six bras :
- LAST : signe close-to-close t, KT de la classe (décision > prévalence TRAIN).
- ADJACENT : LAST + indicateur intervalle t contenu dans t−1.
- DEPTH : LAST + profondeur (1, 2, ≥3) ;
- NESTED : LAST + profondeur + âge (0,1–3,≥4) + close dans moitié basse/haute de l'enveloppe mère (milieu des log extrêmes) ;
- ROLL : LAST + âge et profondeur de la pile, mais localisation close dans enveloppe union fixe des 8 dernières bougies (contrôle de l'enveloppe, nombre de champs même). Ne prétend pas isoler le reste de la pile.
- LAG : LAST + trois champs NESTED datés t−7, mêmes dimensions et support. 
Tables KT TRAIN, support min 20, repli sur LAST ; pas de mise à jour ni réglage en test. Fixture parent contenant, frère après pop, rupture double, égalité, invariance du préfixe lors d'une variation future. Comptages de profondeur, âge, différences de champs NESTED/ROLL, et décisions, réparations, dommages, BA, borne appariée 5% bootstrap circulaire 30 jours/1000 graine fixe. Deux exécutions identiques. 36 bras/replays ; comparer NESTED à LAST, DEPTH, ROLL et LAG. Résultats exploratoires de dates réutilisées, TWIN historique non apparié, aucun modèle promu ni score confirmé à 60% ; réserve intacte. Aucune valeur brute ni prévision publiée.
