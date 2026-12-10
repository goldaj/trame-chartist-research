# J+1 · HULLALIAS : aucun changement de frontière
Bien que le triangle et le polygone soient [distincts sur des exemples construits](../20261210_gram_hull_quadrature/REPORT.md), sur les **1 826 dates** de [HULLGATE](../20261210_s3r_d1_hullgate/REPORT.md) ils ferment exactement aux mêmes moments, ou s’abstiennent ensemble. À l’arrondi original de 1 point de base, les deux ferment 297 fois ; à 5 et 10 pb, respectivement 297 et 298 fois, toujours avec l’accord complet entre les deux sur chaque support. La boîte des signes ferme 571, 560 et 548 fois selon l’arrondi.

Le remplacement de la règle par le polygone ne change donc pas la **frontière** sur ces données. Déclarer un nouveau modèle directionnel ou une grammaire expérimentale supplémentaire sur cet audit serait trompeur. Un contenu propre au polygone serait une autre hypothèse ; aucun modèle n’a été ajusté ici. Deux rejouages identiques, avant 2022 seulement.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/hullalias_d1_868.py`.

**Erratum ultérieur :** [le contrôle D1-864…869](../20261210_valid_daily_clock_sweep/REPORT.md) distingue l’agrégation décalée utilisée ici de son alignement UTC corrigé.
