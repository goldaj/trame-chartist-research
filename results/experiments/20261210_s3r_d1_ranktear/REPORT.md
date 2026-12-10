# J+1 · RANKTEAR
Le transfert de la frontière par permutation inséparable ne fonctionne pas à l’échelle quotidienne. 1 199 émissions sur 1 826 dates, 951 présentes aussi en décalant le volume. Précision équilibrée : **52,241 %** contre **54,521 %** pour TWIN, soit −2,279 points, IC mensuel apparié [−3,781 ; −0,802] points. 189 décisions diffèrent ; Brier 0,247949 contre 0,247736.

Comparatifs : sans classe (coupure identique) 52,747 %, huit jours fixes avec concordance 53,902 %, fenêtre courte 52,309 %. Au support commun des fermetures, l’association contemporaine atteint 53,131 % contre 53,572 % en décalant le volume. Tous ces scores sont calculés sur l'ensemble des 1 826 dates avec repli à TWIN hors support. Le corpus ancien ne sauve pas cette représentation ; ni transfert de l’avantage ni validation indépendante.

Protocole préenregistré avant fit, deux exécutions identiques, réserve fermée. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/ranktear_d1_864.py /tmp/ranktear864`.

**Erratum ultérieur :** [le contrôle D1-864…869](../20261210_valid_daily_clock_sweep/REPORT.md) distingue l’agrégation décalée utilisée ici de son alignement UTC corrigé.
