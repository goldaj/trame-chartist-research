# D1-477 WICKCLUTCH

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/wickclutch_d1.py). Une mèche dominante opposée au signe de l’état saturé remet celui-ci à zéro. L’automate fait passer cinq états initiaux à travers les seize heures connues. Dans la fixture, déplacer une mèche contraire conserve les histogrammes mais change la sortie d'un état neutre ; une mutation après la coupe n’affecte pas le token. Le témoin sans remise à zéro mesure l’effet de cette règle indépendamment des marges.

1 826 jours, 1 706 ajustés. Convergence de tous les états dans **1 248** fenêtres contre **1 401** sans remise à zéro : la règle peut conserver plus de distinctions entre états, pas seulement les effacer. 1 214 tokens et 105 décisions changent contre la rotation ; 99 décisions contre les marges.

Précision équilibrée **53,741 %**, rotation 53,605 %, marges 53,563 %, sans remise à zéro 53,631 %, TWIN 54,521 %. Delta TWIN −0,780 point, IC95 % par mois [−2,373 ; +0,859] ; aucun avantage établi sur les témoins non plus. Brier 0,247847 contre 0,247736 TWIN.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.wickclutch_d1 daily477/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
