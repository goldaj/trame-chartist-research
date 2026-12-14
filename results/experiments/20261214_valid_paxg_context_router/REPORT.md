# VALID — ajouter l’or au choix de l’expert n’améliore pas le test

Tous les bras rejouent les **mêmes origines 2021** : 8 532 heures et 350 jours. Amorçage T4 2020, 2 111 h et 85 j, dont seulement 1 563 et 56 désaccords exploitables par les modèles. La décision reste libre de changer par origine. Six experts H et cinq J satisfont l’admission sur l’amorçage ; mêmes sorties et seuils archivés entre bras.

| Bras | H+1 | J+1 |
|---|---:|---:|
| CUT / TWIN | 53,724 % | 56,627 % |
| Désaccords et marges des experts | 53,516 % | 54,781 % |
| + BTC | 53,661 % | 55,672 % |
| + BTC et PAXG contemporain | 53,640 % | 55,672 % |
| + BTC et PAXG retardé de 24 h | 53,837 % | 54,262 % |
| + BTC et écart relatif BTC−PAXG | 53,640 % | 55,672 % |
| Oracle du menu par origine, réponse connue | 86,669 % | 85,414 % |

À J+1, BTC seul, PAXG contemporain et écart relatif donnent les mêmes scores et comptes de réparations/dégâts (43/46). Le point H+1 du témoin retardé est nominalement au-dessus de CUT (+0,113 point), mais son intervalle couvre zéro **[−0,379 ; +0,602]**. Ne pas en faire un choix détecté en amont. L’or contemporain n’améliore ni le témoin BTC sur les mêmes cas ni la référence. PAXG n'est pas le cours spot de l’or : sa prime et sa cotation en USDT peuvent introduire une autre exposition. La courte période disponible avant le test limite l’inférence, notamment à J+1.

Clôtures Binance épinglées aux checksums, trou exclu sans imputation, dernière clôture de la fenêtre t−1h et copie retardée de 24 h. Les cibles d’amorçage ferment strictement avant l’origine MONITOR ; la réserve reste fermée. Les rapports portent sur le support commun, pas sur les 43 800 h / 1 826 j complets. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=$PWD/deps python paxg_context_router.py RACINE REGISTRE.json SEUILS.json`.
