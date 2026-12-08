# H1-638 BORDERFULLSUPPORT — pas de support pour comparer les horloges

Les 36 éditions d’époque (MXP, PPI, G.17 par mois de référence) rendent possible **sur calendrier** un pilote à horloge unique : après disponibilité des trois valeurs, au plafond **1 440 h sur 20 éditions** (576 h/8 en 2020, 864 h/12 en 2021) et **114 j sur 19 éditions** (42 j/7 puis 72 j/12). Chiffres identiques en volume, pas forcément en dates, quand les fenêtres de chaque bras démarrent à leur propre embargo.

En revanche, l’**intersection** des fenêtres ouvrant sur les trois horloges ne couvre que **446 h sur 12 éditions et 80 j sur 28 éditions** avant le filtre d’apprentissage. Elle produit **zéro origine admissible** aux deux horizons après les minima TRAIN. Ne pas comparer des scores entre horloges pour leur attribuer un effet. Repli plus étroit à préenregistrer : tenter, **après les trois annonces sur la même grille**, d’ajouter les valeurs MXP initiales à PPI/G.17, face au même masque sans MXP et aux valeurs MXP de l’édition précédente. Vérifier les trous de marché et figer origines/plis avant toute comparaison. Ce n’est ni un test des annonces avant G.17, ni une garantie de signal.

**13 journées UTC** communes MXP/G.17, horloges distinctes ; provenance [2019](../20261208_s3r_exotic_borderlate19/REPORT.md), [2020](../20261208_s3r_d1_borderrebound/REPORT.md), [2021](../20261208_s3r_d1_bordercalendar/REPORT.md). Les horaires sont des filtres conservateurs, pas des réceptions mesurées.

[Protocole préalable](PROTOCOL.md), [résultats détaillés](metrics.json). Deux replays exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.borderfullsupport_h1`. Aucun prix ou label lu, aucun fit, aucune réserve.
