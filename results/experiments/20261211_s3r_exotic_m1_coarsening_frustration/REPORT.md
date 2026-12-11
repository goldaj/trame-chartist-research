# H1-1306 · La coupe déphasée fait moins bien que la coupe fixe

Sur **43 800 origines** : regroupement causal **55,575 %**, CUT **55,714 %**, coupe fixe **55,637 %**, durée seule **55,623 %**, histogramme **55,653 %** (TRAIN long). Différence primaire **−0,140 point**, IC95 % apparié mensuel **[−0,261 ; −0,010]**. 678 décisions modifiées. La coupe existe sur 12 130 origines (27,69 %), assez fréquente pour que la simple rareté ne soit pas l’explication complète. TRAIN court **55,693 %**, non sélectionné. Ce test n’écarte pas toutes les coupes multi-échelles.

L’implémentation vectorisée reproduit exactement la [fixture](../20261211_gram_coarsening_frustration/REPORT.md) sur tous les mots à 6 et 8 pas. Douze bougies 15 min à t−3 h ; deux blocs de même support, aucune donnée future ni édition ultérieure. Deux relectures identiques via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_coarsening_frustration_h1_1306.py SORTIE`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).