# D1-727 STUDENTHEAD · Prédire le rendement, puis lire son signe
 
Au lieu d’apprendre le signe, cette tête estime le centre et la dispersion d’une distribution de rendement. La cible de notation reste exactement celle de TWIN, vérifiée sur **1 826 clôtures**. L’échelle variable change typiquement la dispersion dans une fourchette de **0,917 à 1,133 fois** l’échelle fixe (10e–90e percentiles des 1 706 jours ajustés).
 
| Lecture | Exactitude équilibrée sur 1 826 jours | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Student, échelle variable | 53,605 % | 0,247798 | 96 / 112 |
| Student, échelle fixe | 53,631 % | 0,247849 | 95 / 111 |
| Loi normale, échelle fixe | 53,385 % | 0,247866 | 98 / 118 |
| Signe directement ajusté | 52,809 % | 0,247674 | 122 / 151 |
 
Student a un meilleur score directionnel brut que la loi normale, mais faire varier la largeur ne gagne pas face au témoin à largeur fixe (**−0,025 point**, IC95 % par mois −0,469 à +0,430) et reste sous TWIN. En BTC/PAXG, **50,316 % contre 51,503 % en BTC/USDT et TWIN 55,466 %** sur les mêmes 334 jours ; pas de gain. Cible BTC/USD inchangée, pas de PAXG avant son existence, repli TWIN sur dates hors ajustement. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/studenthead_d1_727.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/studenthead_d1_727.py student727/a`.
