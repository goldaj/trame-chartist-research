# H1-649 RANKCYCLE — autant de croisements, d’autres cycles

Les 24 permutations permettent de distinguer, à deux inversions, un cycle à trois éléments de deux échanges séparés. Le témoin préserve exactement le nombre d’inversions dans chaque groupe. Sur les fenêtres ajustables, il existe seulement 48 égalités de rang sur 172 224 groupes ; la règle temporelle des égalités joue peu. Le candidat change **37 654 signatures** et **363 décisions** face au témoin.

Sur **43 800 origines** : **55,595 %** de précision équilibrée contre **55,676 %** témoin, **55,650 %** marges seules et **55,714 % CUT**. Face à CUT : −0,120 point (IC95 mensuel [−0,314 ; +0,064]), face au témoin −0,081 (IC95 [−0,169 ; +0,002]). Brier 0,245555, légèrement meilleur que CUT (0,245642) mais moins bon que les marges seules (0,245549). Pas de progrès attribuable à la structure des cycles.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/rankcycle_h1.py). Deux replays exacts (métriques et prédictions privées) par `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.rankcycle_h1 exotic649/a`. Fixture, conservation des inversions et invariance au futur vérifiées. Réserve fermée.
