# H1-1311 · Les paquets simultanés densifient le découpage sans améliorer CUT

Le parseur ferme sur **32 572/43 800 origines (74,37 %)**, contre 1 075 avec l’ancien parseur de H1-1309 (celui-ci avait aussi des réinitialisations différentes). Score primaire **55,676 %** contre **55,714 %** CUT, delta **−0,038 point**, IC95 % mensuel **[−0,181 ; +0,105]**, 820 décisions changées. Témoin qui ignore les simultanéités dans le même parseur **55,625 %**, durée à frontière identique **55,682 %**, histogramme **55,647 %**. L’apport des paquets se voit dans la couverture, pas dans un gain directionnel établi.

Reproduction de **4 329** fermetures, dont **2 365** sans identité certaine, sur la fixture JS. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_nested_all_orders_h1_1311.py SORTIE`. Prix et proxy volume d’une même place, réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).