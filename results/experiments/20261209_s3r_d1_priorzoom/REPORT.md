# D1-710 PRIORZOOM · La veille choisit la découpe

**53,673 %** en décidant du zoom avant le début du jour décrit ; **53,232 %** avec la grille fixe et **54,521 %** pour TWIN. La différence avec la grille fixe, +0,441 point, reste compatible avec zéro (IC95 % mensuel **−1,382 à +2,377 points**). Le zoom sélectionné donne le plus mauvais Brier du lot ; aucun gain établi.

| Grille | J+1 | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Zoom décidé la veille | 53,673 % | 0,247921 | 109 / 126 |
| Quatre tranches identiques | 53,232 % | 0,247828 | 104 / 129 |
| Même sélecteur une semaine plus tôt | 53,004 % | 0,247821 | 121 / 148 |
| Zoom opposé | 52,419 % | 0,247866 | 129 / 168 |

La somme des amplitudes du premier contre le second demi-jour précédent choisit 2/4/8/10 ou 10/8/4/2 heures sans révision après ouverture. Dans **41,51 %** des jours, le zoom détaille le matin (41,79 % pour la règle retardée). Les deux grilles diffèrent sur **48,03 %** des jours. Même bloc de douze ratios + indicateur de la veille dans les quatre variantes, donc ce drapeau seul ne suffit pas à expliquer les écarts. Le modèle garde 268 décisions différentes de la grille fixe et 224 du témoin retardé. Le protocole porte sur une règle de prévision de résolution, pas sur la capacité à redécouper au vu du jour.

1 826 jours Bitstamp 2017–21 ; 1 706 ajustés et 120 gardent TWIN durant l'initialisation, même seuil et embargo de 20 jours. Cas synthétique : l'altération du jour décrit ne change pas le choix ; modifier la veille peut l'inverser. Réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ni résultat par jour publié.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/priorzoom_d1_710.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/priorzoom_d1_710.py daily710/a`.
