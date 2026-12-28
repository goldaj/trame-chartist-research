# Transport H+1 de la couverture des désaccords de marques

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/1a7ea46d9e1b7f39145e48c01d5def8dad2047ab/results/experiments/20261228_h1_mark_disagreement_cover_clock/PROTOCOL.md). 18 évaluations, 39 329 fixtures abstraites, 865 312 préfixes, 13 905 premières frontières COUNT strictement avant COVER, 2 500 affines et 2 073 durées exactes pour le témoin CLOCK-LAG. 16 SHA d'archives H1 natives, 8 740 TRAIN (2018), deux fois 1 444 DEV (2019), cible close-to-close inchangée. Réinitialisation à toute lacune. Aucun changement de paramètres J+1.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 55,058 | 56,932 |
| AGE | 55,058 | 56,932 |
| LENGTH | 55,058 | 56,932 |
| EMIT | 55,058 | 56,932 |
| COVER | 53,947 | 56,625 |
| COUNT-CLOCK | 54,770 | 56,246 |
| FIX4 | 55,058 | 56,932 |
| CLOCK-LAG | 53,861 | 56,016 |
| TOKEN-LAG | 53,703 | 56,448 |

BA en %. Frontières COVER x COUNT : 272 vs 314 et 262 vs 311, divergences de tokens 878 et 826 dates ; COVER x FIX4 : 1 350/1 384 tokens différents, COVER x CLOCK-LAG : 696/648. Pourtant COVER perd 19/5 bonnes décisions nettes face à LAST, bornes −2,310 et −1,519 point. AGE, LENGTH, EMIT, FIX4 exactement LAST dans les deux fenêtres. COUNT-CLOCK −4/−10 bonnes décisions nettes. COVER dépasse légèrement CLOCK-LAG en point de BA, aucune borne positive. Le contenu et la frontière varient bel et bien mais ne transportent pas le gain. Ne pas retuner.

CUT 55,308% descriptif, non apparié. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <2018H1> <2018Q3> <2018Q4> <2019H1>`. Agrégats uniquement. Aucun 60% confirmé, réserve fermée.
