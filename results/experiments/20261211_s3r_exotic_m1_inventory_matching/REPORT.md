# H1-1307 · Deux règles de rapprochement à expiration

Sur **43 800 origines** : divergence des files **55,674 %**, CUT **55,714 %**, histogramme **55,686 %**, durée **55,648 %**, première expiration de la file ancienne **55,650 %** (TRAIN long). Différence primaire **−0,040 point**, IC95 % apparié mensuel **[−0,135 ; +0,052]**. 503 décisions diffèrent de CUT ; **20 821 origines ferment** (47,54 %). La présence est importante sans gain établi ; le contrôle sans frontière fait légèrement mieux.

Le [coupeur exact](../20261211_gram_inventory_matching_age/REPORT.md) distingue les deux ordres, sans regarder après la première expiration divergente. Impulsions calculées sur 15 minutes closes ; le modèle inclut les mêmes contrôles de contexte à 12 pas pour tous les bras. Deux relectures identiques via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_inventory_matching_h1_1307.py SORTIE`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).