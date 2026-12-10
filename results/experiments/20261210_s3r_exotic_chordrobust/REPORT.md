# H1-1023 · Corde résistante au retrait intérieur

On ferme quand le test de signe contre la corde ne dépend plus d’un point intérieur, sans modifier la série de bougies. 36 853 origines ferment ; le fait de renforcer le test reporte plus de la moitié des coupes du niveau zéro.

| Bras | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Résiste à un point | 36 853 | 55,713 % | 55,603 % |
| Sans retrait, toutes dates | 42 877 | 55,720 % | 55,572 % |
| Sans retrait, même masque | 36 853 | 55,731 % | 55,558 % |
| Résiste à deux points | 22 831 | 55,654 % | 55,616 % |
| Un point, colinéarités admises | 31 183 | 55,708 % | 55,621 % |
| Durée sur la coupe | 36 853 | 55,685 % | 55,612 % |
| Marginales | 0 | 55,666 % | 55,576 % |

Écart principal −0,001 point contre CUT (IC95 % par mois [−0,105 ; +0,099]). Sur mêmes fenêtres, le témoin simple présente un plus haut chiffre sous le TRAIN long, mais pas sous le court ; aucune variante ne bat CUT de façon robuste. Le niveau zéro reproduit exactement les métriques du H1-1021. Deux calculs concordants, réserve fermée, même famille canonique, aucune sortie par cas. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/chordrobust_h1_1023.py /tmp/trame-h1-1023`.
