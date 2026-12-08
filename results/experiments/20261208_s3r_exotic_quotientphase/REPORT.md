# H1-642 QUOTIENTPHASE — phase récupérée, prévision inchangée à l’incertitude près

La phase à l’harmonique correspondant au nombre de rotations minimales restitue exactement le mot original sur les **6 561 mots ternaires** possibles. Vérification aussi sur la cohorte BTC : sur 43 056 fenêtres ajustables, **2 636** combinent symétrie et phase non constante à récupérer (2 189 avec deux ancrages, 447 avec quatre), et 96 sont constantes. Les 40 324 formes à un ancrage restent représentées à l’identique. Le nouveau codage modifie 183 décisions face à la phase d’origine après ajustement.

Sur 43 800 origines, **55,641 %** de précision équilibrée contre **55,665 %** pour la première harmonique de H1-641 (écart −0,024 point, IC95 [−0,082 ; +0,037]), **55,647 %** premier ancrage, **55,633 %** rotation limitée aux motifs ambigus et **55,714 % CUT**. Brier 0,245649 contre 0,245642 CUT. Le mot est maintenant récupérable sans choix arbitraire d’ancrage, mais cela ne démontre aucun bénéfice pour la direction.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/quotientphase_h1.py). Deux replays exacts (métriques et prédictions privées) par `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.quotientphase_h1 exotic642/a`. Pas d’accès à la réserve.
