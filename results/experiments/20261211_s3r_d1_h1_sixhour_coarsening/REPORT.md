# D1-1205 · Le déphasage à six heures ne bat pas TWIN

Sur les **1 826 jours**, la coupe par opposition entre regroupements atteint **52,784 %** contre **54,521 %** pour TWIN, delta **−1,737 point**, IC95 % apparié par mois **[−3,621 ; +0,128]**. Elle modifie 259 décisions. Coupe fixe **52,640 %**, histogramme **52,987 %**, durée seule **52,419 %**. 494 origines ferment (27,05 %). Comme à H+1, la coupe complète reste sous l’histogramme et la référence ; ici seulement elle passe le témoin fixe. Aucune promotion.

Les 72 rendements sont construits en arrière de t−2d, le précontrôle UTC passe, le coupeur vectorisé égale la référence élémentaire sur les mots de six/huit pas. Deux relectures identiques via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_sixhour_coarsening_d1_1205.py SORTIE`. Port de H1-1306, sans incrément du registre canonique. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).