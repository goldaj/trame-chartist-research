# H1-560 MIRRORAXIS

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/mirroraxis_h1.py). Seize heures finies une heure avant la prévision, deux couches discrètes corps/mèches, appariement en réflexion contre rotation de trois crans et marges des deux blocs. Fixture : opposition nulle sous vraie réflexion d’un mot, positive sous rotation à histogrammes identiques. Une modification ultérieure laisse le token inchangé.

Sur 43 800 origines, couverture complète et 43 056 ajustées (repli commun au départ). La rotation change 36 450 mots et 340 décisions ; les marges seules donnent 132 décisions distinctes du candidat. Aucune fenêtre n’est une réflexion exacte sans lettres nulles.

Précision équilibrée : **55,741 % candidat**, 55,705 % rotation, 55,717 % marges, 55,714 % CUT. Delta sur CUT +0,027 point, IC95 % apparié par mois [−0,076 ; +0,126] point. IC contre rotation [−0,044 ; +0,114] et contre marges [−0,025 ; +0,073]. Brier 0,245624, contre 0,245617 rotation et 0,245642 CUT. **Aucun gain établi**, ni objectif atteint. CUT est le témoin fort de cette série ; les repères historiques G1/G2/CX96 ne sont pas recalculés dans cet essai ciblé.

Commande, avec dépendances et corpus historiques du projet : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.mirroraxis_h1 exotic560/a`. Deux exécutions, JSON et sorties privées identiques octet pour octet. Corpus, référence et code empreintés dans les mesures. Réserve fermée, aucun ordre.
