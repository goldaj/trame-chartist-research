# VALID · Le milieu de la paire modifie huit décisions à chaque horizon

Même coupe et même cohorte ; seul le contenu du token change. Le milieu numérique retourne 8 décisions sur 43 800 origines à H+1 (4 corrigées, 4 nouvelles erreurs ; +0,00013 point de précision équilibrée) et 8 sur 1 826 à J+1 (2 corrigées, 6 nouvelles erreurs ; −0,220 point). Le champ n'est donc pas équivalent en prédiction malgré l'arrondi identique à H+1, mais n'apporte pas de gain établi. Les autres codages et les références sont détaillés dans le JSON.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_repairmid_pairs.py) · [Métriques](metrics.json). Deux relectures identiques, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/trame_parallel/valid_repairmid_pairs.py`. Aucun fit, réserve fermée, aucun changement des compteurs ou des références.
