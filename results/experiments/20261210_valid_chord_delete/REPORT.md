# VALID · Qualification historique de la corde résistante

| Horizon | Sans suppression | Un point | Deux points | Un point : retards / disparitions |
|---|---:|---:|---:|---:|
| H+1 (43 800 origines) | 42 877 | 36 853 | 22 831 | 27 079 / 6 024 |
| J+1 (1 826 origines) | 1 788 | 1 516 | 962 | 1 086 / 272 |

Avec une tolérance d’un point *intérieur* retiré, la plupart des coupes sont réellement reportées, pas seulement filtrées. Le chemin cumulé, les extrémités et la cadence restent les mêmes ; ce n’est pas une protection contre la perte d’une bougie. Version qui admet les colinéarités : 31 183 fermetures H+1 et 1 267 J+1 avec un point, 12 694 et 516 avec deux. La couverture baisse assez rapidement : pour un pilote, comparer d'abord la résistance à un point à la corde simple sur le même masque et à la durée pure.

Contrôles préfixes, UTC et parité exacte avec H1-1021/D1-924 pour le niveau zéro, deux exécutions identiques. Aucun fit ni gain prédictif mesuré. Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_chord_delete.py`.
