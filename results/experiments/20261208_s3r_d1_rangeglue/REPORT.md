# D1-523 · RANGEGLUE

Deux plages horaires disjointes restent dans la même clause si les deux recoupent la plage H4 antérieure à la paire. Les plages gardent leur overlap local ; pas d’intersection globale de la clause ni de boucle future. **Six ponts sur six jours ajustables** (0,35 % des 1 706 jours), contre trois pour la fenêtre témoin plus ancienne. Trois mots diffèrent, aucune décision différente contre ce témoin.

Le modèle atteint **53,215 %**, égal au témoin retardé, en dessous de 54,521 % TWIN et de 53,275 % sans dépendance de pont. Le témoin sans pont atteint 53,037 %, avec Brier légèrement meilleur (0,247555 vs 0,247559). Incertitude candidat–TWIN [−2,858 ; +0,188] points. La règle fonctionne sur la fixture mais se déclenche trop rarement pour démarquer ce candidat ; pas de gain établi.

Deux replays identiques et causalité passée ; prix et prédictions par cas privés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.rangeglue_d1 daily523/a`. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/rangeglue_d1.py)
