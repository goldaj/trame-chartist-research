# D1-583 QUOTEPARSE — citer une phrase ou avancer d’une seule lettre

Utiliser le dictionnaire du premier demi-mot pour découper le second atteint **54,097 %**, contre **53,012 %** avec la même taille de dictionnaire mais mots renversés, **53,792 %** à découpage fixe, **54,470 %** marges seules et **54,521 % TWIN**. Face au vocabulaire renversé, +1,085 point nominal (IC mensuel [+0,080 ; +2,137], borne corrigée −0,058), mais pas d’avantage établi après correction. Face à TWIN, −0,424 point (IC [−1,575 ; +0,876]). Le témoin à découpage fixe a un Brier plus bas : 0,247431 contre 0,247627.

Sur 1 706 fenêtres ajustables, 1 412 contiennent au moins une citation (82,8 %), 5 985 lettres au total sont citées ; 1 447 fenêtres ont encore un fragment en attente. L’inversion seule modifie 98 décisions du décodeur. Chaque décision d’émettre est datée au moment où le tampon décide, pas au début de la chaîne citée. Aucun fragment complété fictivement, conservation des lettres et stabilité des préfixes vérifiées. Pas de preuve d’amélioration de direction.

Deux replays CPU exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/quoteparse_d1.py daily583/a`. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/quoteparse_d1.py). Réserve fermée.
