# D1-480 QUOTALOSS

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/quotaloss_d1.py). Même représentation [ORDINALQUOTA](../20261208_s3r_d1_ordinalquota/REPORT.md), deux décodeurs témoins et huit tours qui surpondèrent le groupe d'amplitude à plus grande erreur TRAIN. La médiane et les poids restent dans TRAIN ; la fixture vérifie le poids du groupe plus mal prédit et l'invariance lorsqu'une cible TEST change. Ce n'est pas un sélecteur au moment de la prévision.

1 826 jours, 1 706 ajustés. À découpage adaptatif constant : **53,784 %** contre **53,885 %** avec poids égaux ou Ridge uniforme, 16 décisions distinctes. À coupe fixe : **53,818 %** contre **54,004 %** avec les deux témoins. Le mécanisme ne relève donc aucun des deux découpages. TWIN **54,521 %**, écart du candidat −0,737 point, IC95 % par mois [−2,027 ; +0,558]. Brier candidat 0,247706 contre 0,247684 Ridge adaptatif et 0,247736 TWIN. Aucun gain établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.quotaloss_d1 daily480/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
