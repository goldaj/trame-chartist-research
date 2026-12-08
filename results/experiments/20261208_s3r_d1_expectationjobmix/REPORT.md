# D1-582 EXPECTATIONJOBMIX — le mélange ne tient pas à J+1

Sur les mêmes **114 jours, 19 annonces JOLTS**, le mélange avec interaction atteint **48,593 %**. Témoins : sans interaction 49,329 %, JOLTS seul 53,581 %, SCE seul 54,092 %, précédent SCE 50,831 %, prix et deux horloges 58,760 %, **TWIN 60,166 %** sur ce lot. Face à TWIN, −11,573 points, IC mensuel [−18,781 ; −3,478]. Face aux prix et horloges, −10,166 points, IC [−16,358 ; −3,472]. Le Brier augmente de 0,240901 à 0,244112 face à TWIN.

14 décisions corrigées, 24 dégradées face à TWIN. Sur les **1 826 jours** avec repli hors lot, **53,911 %** contre **54,521 %**, IC du delta [−1,185 ; −0,042] point. Cette combinaison préspécifiée n’est pas utile sur le lot testé. Cela ne réfute pas tous les états macro possibles ; les 114 dates ne constituent que 19 épisodes et l'horizon H1 partage les sources et années. Cinq transitions SCE dans les fenêtres brutes ont été retrouvées sans antidater de parution.

[Résultat H+1](../20261208_s3r_exotic_expectationjobmix/REPORT.md), [protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/expectationjobmix_d1.py). Deux replays exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/expectationjobmix_d1.py daily582/a`. Pas d’ordre, pas de réserve.
