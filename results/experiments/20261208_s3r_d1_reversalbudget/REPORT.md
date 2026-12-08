# D1-564 REVERSALBUDGET — ce qui inverse le mot n’aide pas à prévoir le jour

Sur 1 706 fenêtres ajustables, **749 (43,9 %)** changent de signe avec le retrait d’une seule heure bien choisie ; **1 187 (69,6 %)** avec au plus deux. Le témoin qui enlève les plus anciennes heures de même signe, avec exactement le même budget par fenêtre, inverse le signe dans **388 cas (22,7 %)**. La position et la masse des retraits changent 1 595 signatures et 74 décisions face à ce témoin. Il s’agit du signe de la somme des corps déjà clos, jamais du label de demain.

Sur **1 826 jours**, **52,572 %** contre **52,893 %** témoin, **52,817 %** marges seules et **54,521 %** TWIN. Écart vs TWIN −1,949 point (IC95 mensuel [−3,665 ; −0,095]) et Brier 0,247830 vs 0,247736 TWIN. Le certificat est mathématiquement vérifiable mais n’améliore pas la direction dans cet essai.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/reversalbudget_d1.py). Deux replays exacts (métriques et prédictions privées) par `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.reversalbudget_d1 daily564/a`. Vérification exhaustive sur 243 mots de cinq signes et 32 choix de retraits par mot, neutralité et invariance au futur. Réserve fermée.
