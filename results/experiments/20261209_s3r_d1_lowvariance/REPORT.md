# D1-718 LOWVARIANCE · Les axes qui reconstruisent le mieux ne prédisent pas le mieux

Les quatre grands axes reconstruisent **83,77 %** de l'énergie des champs sur les jours évalués et donnent **52,868 %** de précision équilibrée. Les quatre axes intermédiaires ne reconstruisent que **12,72 %**, mais font **54,300 %** et ont le meilleur Brier brut. Cela illustre une différence entre compression et prévision ; **aucun des trois groupes ne bat TWIN 54,521 %**.

| Champs utilisés | Part de variance TRAIN | Énergie sur évaluation | J+1 | Brier |
|---|---:|---:|---:|---:|
| TWIN | — | — | 54,521 % | 0,247736 |
| 4 plus hautes composantes | 83,95 % | 83,77 % | 52,868 % | 0,247951 |
| 4 intermédiaires | 12,51 % | 12,72 % | 54,300 % | 0,247486 |
| 4 plus basses | 3,54 % | 3,51 % | 53,969 % | 0,247728 |
| 12 champs, base complète | 100 % | 100 % | 53,376 % | 0,247690 |

L'écart directionnel grands axes moins intermédiaires est −1,432 point, IC95 % par mois **−3,206 à +0,351**. L'avantage Brier des axes intermédiaires n'est qu'un point descriptif, et les coefficients ne sont pas rechoisis après lecture de ces résultats. Les quatre dimensions de chaque groupe ont le même budget. La base complète et le token d'origine ont **exactement les mêmes directions** et des probabilités qui diffèrent au plus de **1,11×10⁻¹⁶**. Une rotation linéaire seule n'a rien inventé.

Axes appris sur covariance centrée TRAIN, sans blanchiment ; énergie d'un écart au centre TRAIN mesurée sur les origines ajustables, sans prétendre extrapoler une variance d'échantillon indépendant. Fenêtre de 24 heures close, 1 826 jours 2017–21 dont 1 706 ajustés, même embargo de vingt jours, réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/lowvariance_d1_718.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/lowvariance_d1_718.py daily718/a`.
