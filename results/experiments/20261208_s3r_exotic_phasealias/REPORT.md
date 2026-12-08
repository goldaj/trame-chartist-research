# H1-556 PHASEALIAS — résultat exploratoire

Deux lectures à deux minutes décalées d’une minute donnent au moins un conflit de signes dans **37 029/43 056 fenêtres (86,0 %)**. Le témoin à histogrammes identiques change 34 994 mots ; l’ajout de l’appariement change 260 décisions par rapport aux marges. La fréquence des conflits est une propriété des échantillonnages, pas une fréquence d’erreurs de prévision.

Précision équilibrée **55,656 %** contre 55,575 % déphasage, 55,679 % marges et 55,714 % CUT. Écart vs CUT −0,059 point, IC95 [−0,185 ; +0,061]. Brier nominal 0,245594, que les marges seules battent (0,245585). Aucun avantage établi de l’appariement.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/phasealias_h1.py). Bitstamp BTC/USD, 43 800 origines, réserve 2022–26 fermée. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/phasealias_h1.py exotic556/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `3877d02e7db410a55ebe2e335e5b05fc668fa7896373cddabb623c550579c117`. Aucun ordre.
