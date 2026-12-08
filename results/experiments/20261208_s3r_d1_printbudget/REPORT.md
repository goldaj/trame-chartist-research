# D1-487 PRINTBUDGET

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/printbudget_d1.py). Le nombre d'échanges Binance observé sur les six premières heures fixe un budget ; lorsqu'il est atteint, la frontière coupe les prix Bitstamp déjà observés aux mêmes heures. Les témoins utilisent le volume, une coupe à six heures, ou font tourner le nombre d'échanges sans changer son histogramme. Fixture de frontière irréversible ; une insertion après la coupure ne décale pas la fenêtre.

1 826 jours, 1 576 couverts, 1 443 ajustés. Le budget atteint dans 1 325 cas (91,8 %), **558 durées** différentes du témoin volume ; 859 tokens et 38 décisions différents du témoin tourné. Sur les mêmes jours, précision équilibrée **52,985 %**, volume 52,853 %, fixe 52,561 %, rotation 52,860 %, marges 53,190 %, TWIN **54,124 %**. Delta sur TWIN −1,139 point, IC95 % par mois [−2,788 ; +0,453]. Sur toute la cohorte : **53,605 % contre 54,521 %** pour TWIN. Brier 0,248188 contre 0,247736 TWIN global. Aucun gain établi sur les témoins ou TWIN.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.printbudget_d1 daily487/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
