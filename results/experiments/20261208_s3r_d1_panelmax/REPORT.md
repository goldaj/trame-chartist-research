# D1-529 · PANELMAX

Audit sans fit des **neuf** bras principaux évalués consécutivement entre D1-513 et D1-528 ; les audits/contrôles sans prévision ne comptent pas. Neuf séquences de décisions distinctes, 1 826 origines et références identiques. Les 5 000 relectures de mois gardent l’appariement entre modèles. La borne simultanée vise la sélection du meilleur dans ce panneau, pas les centaines de tests antérieurs.

Le meilleur point du panneau est [D1-522](../20261208_s3r_d1_industryday/REPORT.md), **54,775 % contre 54,521 % TWIN**, +0,254 point nominal. Borne inférieure unilatérale 95 % quand il est seul : −0,448 point ; simultanée pour les neuf : −1,885 point (marge de 2,139 points). Retirer 2019 sans changer de candidat ni réentraîner donne **−0,126 point**. Les autres retraits isolés laissent un écart positif, d’où une dépendance particulière à 2019. Aucun résultat de ce panneau ne confirme un gain, et corriger sur neuf tests ne valide pas toute la recherche.

Deux audits identiques et repli exact TWIN vérifié. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.panelmax_d1` après replay des neuf cycles. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/panelmax_d1.py)
