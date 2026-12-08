# D1-483 SPANDIFFUSION

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/spandiffusion_d1.py). Le graphe médiane–fourchette de [SPANCOHORT](../20261208_s3r_d1_spancohort/REPORT.md) propage les corps nets relatifs des quatre blocs. Mêmes marges, un et deux pas de propagation comparés à un échange des nœuds centraux du graphe, sans déplacement des corps. La fixture établit qu'un corps indirect peut modifier le dernier nœud après deux pas seulement ; le contrôle de mutation future est conservé.

1 826 jours, 1 706 ajustés. Le deuxième pas modifie les champs **1 392** fois mais seulement **17 décisions** face à un pas ; 42 face au graphe échangé. Précision équilibrée **53,461 %**, un pas 53,436 %, graphe échangé 53,792 %, marges 53,571 %, TWIN **54,521 %**. Delta TWIN −1,059 point, IC95 % par mois [−2,139 ; +0,005]. Brier 0,247902 contre 0,247736 TWIN. Aucun gain établi, et ne pas optimiser le nombre de pas sur ces jours après coup.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.spandiffusion_d1 daily483/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
