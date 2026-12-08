# H1-715 GRIDCARRY : la suite des franchissements n'apporte pas de gain directionnel

| Variante | Exactitude équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | référence |
| grille originelle, ordre observé | 55,682 % | 0,245589 | 440 / 457 |
| grille originelle, ordre permuté | 55,704 % | 0,245595 | 413 / 420 |
| demi-maille déphasée | 55,639 % | 0,245587 | 397 / 432 |
| marges sans grille | 55,687 % | 0,245603 | 315 / 329 |

Écart ordre observé−permuté : −0,023 point, IC 95 % mensuel apparié [−0,094 ; +0,048] ; écart vs CUT −0,033 [−0,162 ; +0,102]. L'ordre change les descripteurs sur 18 292 des 43 056 origines ajustables (43 800 origines au total), mais ne bat pas le même inventaire hors ordre. Le déphasage change 42 201 descripteurs et n'est pas préférable pour la direction, malgré le meilleur Brier descriptif. Le test ne démontre ni causalité économique ni rentabilité.

[Protocole](PROTOCOL.md) gelé avant calcul (`7ea27f024611feb1db2873aeeeb7fd881e95d5cf`), [code](../../../research/token_grammar/gridcarry_h1.py), [métriques](metrics.json). Module H1, paramètres CUT via 54 dans triscope, même comparaison H+1 ; G1/G2/CX96 restent des repères historiques non rejoués dans ce test marginal. Fixtures de taille/phase, collision d'inventaire et mutation future. Commande depuis le corpus épinglé : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/gridcarry_h1.py OUT`. Deux exécutions CPU 2,31 s et 2,09 s, identiques octet pour octet pour les métriques et l'archive privée. Pas de prix ni de prédiction par origine publiés, réserve 2022–26 fermée.
