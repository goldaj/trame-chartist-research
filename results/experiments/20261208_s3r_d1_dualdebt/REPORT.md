# D1-465 DUALDEBT — résultat exploratoire

Une fermeture exige que corps et mèches aient accumulé assez de signal en sens opposés. **393/1 706** fragments se ferment selon cette règle, et **1 074** frontières ou statuts diffèrent du corps seul. La comparaison au corps seul change 135 prévisions.

Précision équilibrée **54,580 %**, contre 53,469 % corps seul, 53,800 % fixe, 54,317 % marges et 54,521 % TWIN. Écart vs TWIN +0,059 point, IC95 [−1,362 ; +1,421] ; intervalle aussi compatible avec zéro vs corps seul et coupe fixe. Brier 0,247788 contre 0,247736 TWIN. Le léger écart ne justifie ni de retenir la règle ni de l’ajuster sur ces jours.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/dualdebt_d1.py). Bitstamp BTC/USD, 1 826 origines, seuil et repli inchangés. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dualdebt_d1.py daily465/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `f4166e408e421c2b2148de3bccf5f4c9e18ef67fb8033f9eee8b059863b843a5`. Réserve 2022–26 fermée, aucun ordre.
