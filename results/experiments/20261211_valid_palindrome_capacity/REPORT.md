# VALID — Décodeur plus large et plus longtemps entraîné sur clauses palindromiques

Deux rejeux identiques, compris entre 5,76 et 6,15 s réelles par rejeu (5,76 à 6,14 s CPU utilisateur + système), sur un fil pour les deux horizons ensemble. Reproduction exacte du Ridge des deux pilotes. Le 8-unités a 112 paramètres ; le 32-unités en a 448. Tous les nombres ci-dessous utilisent les mêmes origines et, pour le MLP, la moyenne des probabilités des deux graines avant le seuil historique.

| Décodeur | H+1 (43 800 origines) | J+1 (1 826 origines) |
|---|---:|---:|
| Référence CUT / TWIN | 55,714 % | 54,521 % |
| Ridge | 55,713 % | 53,826 % |
| 8 unités, 12 mises à jour | 55,693 % | 54,156 % |
| 8 unités, 48 mises à jour | 55,703 % | 53,368 % |
| 32 unités, 12 mises à jour | 55,687 % | 53,300 % |
| 32 unités, 48 mises à jour | 55,664 % | 52,614 % |

Le contraste fixé 32 × 48 donne −0,050 point à H+1 (IC par mois [−0,194 ; +0,088]) et −1,906 point à J+1 [−4,252 ; +0,351]. Brier moins bon aux deux horizons. L’erreur d’apprentissage diminue à chaque comparaison 12→48, mais la précision équilibrée baisse dans trois des quatre comparaisons. À J+1, 32 × 48 donne 52,682 % et 51,970 % séparément selon la graine. Ce bilan n’exclut pas les autres modèles ; ici ce n’est pas le manque de largeur ou de mises à jour qui expliquait l’absence de gain.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_palindrome_capacity.py`. Réserve fermée ; aucun nouveau canon.
