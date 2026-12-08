# H1-546 FLOWHALF-FIT — résultat exploratoire

L'ordre des achats initiateurs au sein de l'heure apporte une information descriptive distincte ([audit H1-545](../20261208_s3r_exotic_flowhalves/REPORT.md)), **mais n'améliore pas la direction dans ce test**. Des 3 586 heures réconciliées, 3 453 joignent un témoin valide du même créneau UTC la veille et CUT, et 2 078 peuvent être ajustées après le minimum TRAIN. Les deux premiers novembre ont zéro et 696 cas TRAIN à leur ouverture : repli normal ; seulement trois novembre principaux ajustés. Les intervalles par mois ne compensent pas cette faible diversification.

- Sur les 2 078 heures ajustées : **54,951 %** contre **55,097 % CUT**, **55,144 % marges**, **55,144 % proxy couleur** et **55,001 % témoin de la veille**. Candidat − CUT : −0,146 point, IC95 [−0,751 ; +0,303]. 20 décisions différentes contre les marges, 21 contre CUT.
- Sur 43 800 origines, avec repli CUT hors support : 55,707 % contre 55,714 %, Brier 0,245645 contre 0,245642. La réserve 2022–26 est fermée ; pas d'ordre ni de prétention à l'indépendance interplaces.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/flowhalf_fit_h1.py). Rejouer depuis le dossier de travail avec les entrées épinglées : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/flowhalf_fit_h1.py exotic546/a`, répété dans `b`, fichiers identiques. Prédictions privées, SHA-256 `c15a4aa63e403fffdbb15515adb527b115e5c2647be1c720ab0707a288a48e06`.
