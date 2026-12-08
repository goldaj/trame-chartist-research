# D1-635 PORTFOLIOBUDGET : le choix pré-2017 ne bat pas TWIN
La sélection hors pli pré-2017 retient **les rangs seuls**, avec ou sans les deux pénalités. Le panier des quatre grammaires n'est pas retenu comme candidat, mais il sert de témoin. Les coefficients sont ensuite ajustés sur 1 785 cibles antérieures au 1er janvier 2017 avec 20 jours d'embargo strict (dernière cible 11 déc. 2016 UTC), puis gelés. L'étiquette MONITOR n'est lue qu'après matérialisation de la sélection.

| Bras sur 2017–21 (1 826 jours) | Exactitude équilibrée | Brier |
|---|---:|---:|
| Choix gelé, identique avec ou sans pénalité | 51,819 % | 0,247746 |
| Moyenne des quatre modèles gelés | 51,124 % | 0,248319 |
| Choix uniforme parmi les quatre singletons (moyenne des scores) | 50,581 % | — |
| TWIN | 54,521 % | 0,247736 |

Vs moyenne +0,695 point, IC 95 % apparié [−1,071 ; +2,507], incertain. Domaines des singletons 47,728–52,630 % : le corps H6, qui n'était pas choisi en TRAIN, arrive devant les rangs après coup ; il ne devient pas candidat pour autant. Vs TWIN −2,702 points [−5,189 ; −0,194], comparaison descriptive entre un ensemble gelé et un repère de méthodologie distincte. La pénalité n'a changé ni le choix ni les décisions.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/portfoliobudget_d1.py) · [Sélection irréversible dans le script](selection.json) · [Métriques](metrics.json). Deux exécutions identiques (0,61 et 0,62 s) y compris l'archive privée, avec corpus et archive de D1-634 épinglés. `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/portfoliobudget_d1.py OUT`. Aucun prix ou vecteur par date publié, réserve 2022–26 fermée.
