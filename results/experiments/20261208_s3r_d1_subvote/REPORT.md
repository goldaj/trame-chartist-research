# D1-570 SUBVOTE — même bougies, regroupements différents

Le vote emboîté de trois clauses contiguës atteint **52,207 %** de précision équilibrée, sous les clauses entrelacées (**53,741 %**), les marges et vote plat (**52,953 %**) et **TWIN (54,521 %)**. Écart face à TWIN −2,314 points, IC mensuel [−4,114 ; −0,526] point. Le témoin entrelacé fait mieux en score de Brier aussi (0,247187 contre 0,248054), mais ne dépasse pas TWIN en direction.

Sur les 19 683 mots ternaires de 9 signes, l’arborescence change le signe de sortie de 4 842 par rapport au témoin à feuilles entrelacées et de 3 348 face au vote plat. Sur 1 706 jours ajustables, elle change la sortie brute sur 443 jours face au témoin entrelacé et 308 face au vote plat ; le décodeur final prend 290 décisions différentes de l’entrelacé. Le regroupement compte donc réellement, mais sous cette forme ne donne pas une meilleure prévision. Il ne faut pas lire ces scores comme une validation de la famille entière.

[Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/subvote_d1.py). Deux replays exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/subvote_d1.py daily570/a`. Fixtures, conservation causale, 1 826 jours et seuil TWIN, réserve fermée.
