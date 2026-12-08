# H1-641 NECKLACEPHASE — la phase de rotation ne dépasse pas CUT

Sur 43 056 fenêtres ajustables, **2 732 motifs (6,34 %)** ont plusieurs rotations minimales. La phase moyennée diffère du premier ancrage dans exactement ces cas, et modifie 148 décisions sur l’ensemble du test après apprentissage. Une phase tournée d’un pas propre au préfixe change 40 233 valeurs et 422 décisions. Le couple mot canonique + indice précis reconstruit les signes dans le test ; la phase moyennée n’est pas ce code réversible.

Sur 43 800 origines, **55,665 %** de précision équilibrée contre **55,647 %** premier ancrage, **55,646 %** rotation témoin, **55,561 %** forme sans phase et **55,714 % CUT**. Face à CUT : −0,049 point (IC95 mensuel [−0,184 ; +0,086]). Face à la forme seule : +0,104 point (IC95 [−0,006 ; +0,209]), pas de gain établi. Brier 0,245648 contre 0,245642 CUT.

Limite : les rotations minimales forment un ensemble symétrique et leur première harmonique s’annule dès qu’il y a plusieurs ancrages. Une harmonique conditionnée par le nombre d’ancrages pourrait distinguer, par exemple, les deux phases d’une alternance périodique là où la moyenne vaut zéro. À tester sur fixture comme hypothèse distincte, pas à sélectionner maintenant.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/necklacephase_h1.py). Deux replays exacts (métriques et prédictions privées) par `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.necklacephase_h1 exotic641/a`. Pas d’accès à la réserve.
