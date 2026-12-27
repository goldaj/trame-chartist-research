# Protocole — le retournement H+1 est-il commun aux deux numéraires ?

Suite du [test d'orientation H1](../20261227_h1_orientation_stability_transport/REPORT.md), association négative du dernier signe sur TRAIN 2018. Tester si une cotation BTC en EUR et USD sur la même place présente une relation similaire, ou si le retournement est surtout lié au prix de clôture propre à une devise. Il s'agit d'un diagnostic, pas d'une preuve de mécanisme de spread/bid-ask ni d'une opportunité de trading.

Deux séries natives Bitstamp BTC/USD et BTC/EUR, six mois chacune (Jan–Juin 2018), SHA fixés dans lecteur du [lot précédent](../20261227_h1_cross_quote_volume_leadership/REPORT.md), grille exacte 4344 h chacune, aucun Binance, aucun autre accès. TRAIN Q1, TEST Q2, origine t≥2 dans chaque bloc, cible signe close t+1 du numéraire choisi ; tous bras support identique par date, pas de frontières de trimestre traversées. Comparer les classements sur cibles distinctes (pas substituer EUR à USD). Les signaux contemporains d'autre devise sont diagnostics de synchronisation idéale des archives, sans preuve de réception ; le signal décalé à t−1 est témoin de prudence mais non garantie point-in-time. 
6 bras par cible :
- LAST signe propre à t;
- OTHER-FRESH signe autre à t;
- JOINT-FRESH signe propre × signe autre à t;
- COMMON-FRESH signe de la somme des deux rendements log t, les rendements sont sans dimension, aucun niveau converti;
- OTHER-LAG autre à t−1;
- JOINT-LAG signe propre × autre à t−1.
Tables KT par état, seuil prévalence TRAIN de la cible, support min20, repli LAST pour JOINT, prior pour autre seul si sous-support. Pas de réglage, même cohorte et cibles. BA, différence et borne appariée bootstrap circulaire 24h/1000 graine fixe par cible, corrections, dommages, flips. Diagnostic distinct : différence des probabilités conditionnelles de y selon signe de chaque série à t et retardée (bootstrap TRAIN/TEST 24h/168h), proportion de signes courants et cibles en désaccord. Décomposer la BA de LAST, sur groupes de signes courants en accord/désaccord, avec dénominateurs de la cohorte globale ; publier rappel de chaque classe si défini, ne pas annoncer un résultat de sous-cohorte comme global. Comparer effet propre et croisé sur mêmes données, pas de présomption de spread ni de causation. Fixtures et SHA, double exécution CPU <60s. 12 bras/replays ; CUT historique non apparié, aucun modèle promu ni score à 60% confirmé, réserve intacte. Aucune valeur brute ni prévision par date.
