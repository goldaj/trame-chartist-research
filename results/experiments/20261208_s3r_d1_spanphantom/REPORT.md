# D1-488 SPANPHANTOM

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/spanphantom_d1.py). Sur les quatre blocs de [SPANCOHORT](../20261208_s3r_d1_spancohort/REPORT.md), retirer les mèches conserve les médianes mais fait disparaître certains arcs. Le token encode ces arcs et les chaînes mixtes. La fixture fait disparaître un arc sans créer de faux arc, et la fenêtre n'est pas modifiée par une mutation des données ultérieures.

1 826 jours, 1 706 ajustés. **3 768** arcs dépendent des mèches (occurrences dans les fenêtres, non des événements indépendants). Au moins une chaîne mixte dans **766 fenêtres** (44,9 %). L'échange des blocs centraux modifie 883 tokens et 34 décisions. Précision équilibrée **53,571 %**, témoin échangé 53,470 %, témoin graphe sans distinction 53,664 %, marges 53,622 %, TWIN **54,521 %**. Delta TWIN −0,949 point, IC95 % par mois [−2,035 ; +0,198]. Brier 0,247928 contre 0,247736 TWIN, pas de gain établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.spanphantom_d1 daily488/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
