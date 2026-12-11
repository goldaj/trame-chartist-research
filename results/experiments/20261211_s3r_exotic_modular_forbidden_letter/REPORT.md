# H1-1280 · Lettre interdite par deux récurrences

**55,691 %** contre **55,714 %** CUT, écart −0,023 point (IC95 % par mois [−0,115 ; +0,073]). Retirer le reste interdit 4 ou 5 donne le même score global. Histogramme 55,720 %, coefficients uniques 55,698 %, sans constante 55,720 %, durée 55,682 %. Le routage sur fermetures donne 55,726 % sans preuve d’amélioration. TRAIN court 55,656 %, étendu 55,353 %.

5 989 fermetures sur 43 800 origines (13,67 %), 5 290 / 615 / 75 / 9 de 5 à 8 lettres. TRAIN long 4 533. Le contrôle sans constante ferme 697 fois. L’impossibilité du symbole change bien le découpage mais n’améliore pas la direction dans ce pilote.

Fixture Python exhaustive et contrôle des suffixes, deux sorties identiques : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/modular_forbidden_letter_h1_1280.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/modular_forbidden_letter_h1_1280.py). Pas d’accès à la réserve ni de promotion.
