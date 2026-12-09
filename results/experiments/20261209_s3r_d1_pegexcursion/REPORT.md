# D1-658 · PEGEXCURSION — l'ordre des écarts de stablecoins ne bat pas TWIN

**53,420 % contre 55,905 % pour TWIN sur les mêmes 590 jours**, 20 mois ajustés, écart −2,486 points avec intervalle par mois [−5,272 ; +0,099]. Sur les 1 826 jours avec repli, 53,715 % contre 54,521 %, 51 corrections et 66 dégradations ; Brier 0,247820 contre 0,247736. Sur support commun, l'ordre renversé atteint 55,096 %, les marges seules 53,483 %, le témoin de la veille 52,393 %. Aucune preuve en faveur de la chronologie de retour testée.

**Leçon de grammaire :** temps positif déjà fermé + éventuelle queue positive = temps positif total ; idem pour le négatif. L'assertion est vraie ligne par ligne. Conditionnellement aux marges, les trois champs bruts de durée n'apportent au plus que l'information de la queue et de son signe ; ils ne décrivent pas la distribution des durées des voyages antérieurs. On ne doit pas compter les trois champs comme trois informations indépendantes. Le ratio USDC/USDT ne mesure pas USDT/USD.

[Protocole](PROTOCOL.md), [agrégats et empreintes d'entrée](metrics.json), [outil](../../../research/token_grammar/pegexcursion_d1_658.py). Deux replays exacts ; aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/pegexcursion_d1_658.py daily658/a`.
