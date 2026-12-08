# D1-572 WALKBACK — retracer une suite plutôt que la compenser

La fermeture qui exige l’inverse exact atteint **53,071 %**, contre **52,495 %** pour l’opposé dans le même ordre, **52,156 %** pour le simple retour de la somme des signes à zéro, et **54,521 % TWIN**. Face au simple retour, +0,915 point, IC mensuel [−0,445 ; +2,427] ; face à TWIN, −1,450 point, IC [−3,252 ; +0,323]. Pas de gain établi. Les marges seules donnent 52,791 %.

Sur 1 706 fenêtres ajustables, une clause se ferme dans 680 fenêtres en ordre inverse, 564 en ordre direct et 1 340 avec la simple somme. L’inverse et le direct changent 170 décisions finales. L’essai valide une différence de syntaxe, pas une amélioration de direction. Les bougies sont quantifiées, donc il ne s’agit pas d’un retour exact en prix. Les sorties restent figées par préfixe et les clauses ouvertes sont censurées.

Deux replays CPU exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/walkback_d1.py daily572/a`. En plus des fixtures intégrées, vérification hors marché du triplet à histogrammes identiques `[+ 0 − + 0 −]`, `[+ 0 − − 0 +]`, `[+ 0 − − + 0]` : respectivement inverse, direct, et somme seule. Réserve fermée. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/walkback_d1.py).
