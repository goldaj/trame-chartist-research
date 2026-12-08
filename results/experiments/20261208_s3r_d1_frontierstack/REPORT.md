# D1-476 FRONTIERSTACK

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/frontierstack_d1.py). Deux piles gardent les clôtures passées que leur suite n’a pas égalées ou dépassées dans le sens haut ou bas. Le token donne tailles et âges moyens, sans attribuer de durée future. Le témoin préserve ancrages et toutes les valeurs, tourne les quatorze clôtures intérieures de trois rangs. La fixture sépare les piles à ancrages et histogrammes identiques ; la mutation après la coupe ne change rien.

Couverture 1 826 jours, 1 706 ajustés. Le token change sur les 1 706 fenêtres ajustées contre témoin, mais seulement 49 décisions ; 21 décisions changent contre les marges. Moyennes : 4,15 sommets hauts encore en pile, 4,81 bas sur 16 heures.

Précision équilibrée : **54,097 %**, TWIN 54,521 %, marges 54,461 %, témoin rotation 54,911 %. Écart TWIN −0,424 point, IC95 % par mois [−1,760 ; +1,013]. Le témoin dépasse le candidat de 0,814 point sur cet essai, IC apparié [+0,029 ; +1,573] ; ce n’est pas un gain établi face à TWIN. Brier candidat 0,247756 contre TWIN 0,247736. Ne pas optimiser la rotation après coup.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.frontierstack_d1 daily476/a`. Double exécution, mesures et prévisions privées identiques octet pour octet. Réserve fermée, aucun ordre.
