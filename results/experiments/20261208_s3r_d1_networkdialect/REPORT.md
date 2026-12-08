# D1-473 NETWORKDIALECT — résultat exploratoire

Le rythme de blocs connu avant la fenêtre prix choisit 4+8 ou 8+4. Sur 467 jours couverts et **339 ajustables**, 162 sont classés rapides et 168 changent de frontière face au témoin réseau retardé. Le choix de coupe change 53 décisions contre ce témoin.

À couverture égale : **52,563 %** contre 56,945 % retardé, 54,694 % fixe, 53,043 % marges et **58,214 % TWIN**. Écart vs TWIN −5,652 points, IC95 [−10,109 ; −0,984]. Sur toute la cohorte avec repli : 53,478 % contre 54,521 %, Brier 0,248085 contre 0,247736. La référence élevée sur le sous-ensemble ne vaut pas sur toute la série ; le découpage exogène ne l’améliore pas. Pas de retouche du seuil sur les mêmes jours.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/networkdialect_d1.py). Bitstamp et le cache d’un observateur de blocs déjà épinglés, 1 826 origines. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/networkdialect_d1.py daily473/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `09c77fdedcd21331605f0baf52c0018c7ce5740d1f88c604a571c5de292599e8`. Réserve 2022–26 fermée, aucun ordre.
