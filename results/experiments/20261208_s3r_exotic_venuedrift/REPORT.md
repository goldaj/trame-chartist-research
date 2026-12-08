# H1-536 VENUEDRIFT

Un choc d'une place est-il suivi à l'heure suivante d'un choc de même signe sur l'autre ? Les chocs sont normalisés sur le passé et les occurrences déjà synchrones sont exclues du comptage des transmissions. Sur 36 611 fenêtres ajustées, 54,91 % des retours Bitstamp et 38,90 % des retours Binance franchissent leur seuil respectif. Inverser le sens temporel change 6 167 fenêtres (16,84 %). Le déphasage augmente la moyenne des fréquences signées absolues (5,27 % contre 1,00 %), donc il ne conserve pas la densité des transmissions ; les marges fixes restent le témoin le plus direct.

BA : **55,702 %** pour le token, 55,700 % pour les marges seules, 55,697 % pour l'inversion du temps, 55,695 % pour le déphasage et 55,714 % pour CUT. Le token change trois décisions contre marges ; écart +0,002 point, IC95 blocs mois [−0,005 ; +0,009]. Contre CUT, −0,012 [−0,066 ; +0,036]. Brier 0,245646, analogue aux témoins, CUT 0,245642. Rien ne démontre une avance réelle de réception ni un gain de prévision.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/venuedrift_h1.py). Plis mensuels, seuil et repli CUT conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/venuedrift_h1.py exotic536/a` ; répéter avec `exotic536/b`.
