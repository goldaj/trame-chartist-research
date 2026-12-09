# H1-785 · TICKETFLOW

Le différentiel est la part de déséquilibre d'achat pondérée par **volume BTC** moins la moyenne des déséquilibres horaires pondérée par le **nombre total de transactions**. L'écart absolu médian est de **0,323 point** ; ce n'est pas un décompte d'achats initiateurs. La décomposition change **sept décisions** face aux marges et quatre face aux tailles tournées. Elle n'améliore pas le sens prévu.

| Variante | Sur 36 639 heures communes | Global (43 800 origines) |
|---|---:|---:|
| CUT | 56,154 % | 55,714 % |
| Marges seules | 55,939 % | 55,533 % |
| Contrainte taille×flux | 55,925 % | 55,521 % |
| Tailles décalées | 55,931 % | 55,526 % |
| Volume moins temps | 55,942 % | 55,535 % |

Sur support, −0,229 point contre CUT (IC apparié mensuel [−0,404 ; −0,048]) et −0,014 point contre les marges (IC [−0,027 ; −0,003]). Sur l'ensemble, 753 corrections / 835 dégradations ; Brier amélioré face à CUT (0,245554 contre 0,245642), mais le témoin marges suffit à cette amélioration. Le contraste volume−temps est déjà une combinaison linéaire de deux champs du socle ; il sert de témoin de paramétrisation de Ridge et n'ajoute pas d'information. Il ne faut pas le présenter comme une nouvelle source.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/ticketflow_h1.py) · [Métriques et empreintes des archives](metrics.json). 37 674 fenêtres datées complètes avant seuil d'entraînement ; aucune fenêtre complète rejetée pour un compte ou volume nul. Deux relectures CPU identiques (1,56 et 1,26 s), fixtures algébriques et causales vérifiées. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.ticketflow_h1 exotic785/a`, puis `b`. Une seule cible Bitstamp, réserve fermée, pas de redistribution de cours.
