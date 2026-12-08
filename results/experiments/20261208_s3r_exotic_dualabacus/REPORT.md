# H1-660 DUALABACUS — préserver les fractions des deux signes

Les deux réserves distinctes émettent lors de **37,28 %** des barres, contre **19,38 %** pour une réserve unique et **13,95 %** sans mémoire, sur fenêtres chevauchantes. Le modèle change 340 décisions face à la réserve unique, mais n’améliore pas la direction : **55,601 %**, contre **55,578 %** réserve unique, **55,618 %** sans mémoire et **55,714 % CUT**. Face à la réserve unique, +0,023 point, IC mensuel [−0,073 ; +0,117] ; face à CUT, −0,113 point [−0,257 ; +0,030]. L’augmentation de la fréquence de token ne suffit pas.

Les tests vérifient la conservation nette par préfixe, la borne des fractions pour les deux variantes à mémoire, l’invariance d’échelle et l’absence de lecture du futur. Les marges utilisent `log1p` des masses positives et négatives sur la fenêtre normalisée, et le témoin sans mémoire expose la somme des résidus écartés seulement comme diagnostic final, jamais comme entrée de l’émission suivante. Il n’y a ni ordre intrabar ni changement de cible.

Deux replays CPU exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dualabacus_h1.py exotic660/a`. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/dualabacus_h1.py). Réserve fermée.
