# Stabilité des marques du mouvement déjà résolu — H+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/80f58801e9340471cad72b12a4a9f059c3876f0a/results/experiments/20261228_h1_resolved_mark_stability_context/PROTOCOL.md). 22 évaluations sur 8 740 heures TRAIN (2018) et deux fenêtres DEV de 1 444 heures (août-septembre et novembre-décembre 2019). 16 archives natives SHA-256 vérifiées. 2 500 fixtures, dont 840 où les accords START/ARRIVE diffèrent, invariance affine. Les accords sont calculés uniquement sur les deux chandelles déjà clôturées. Aucun poids de label, aucun changement de cible.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 55,058 | 56,932 |
| START | 55,638 | 56,839 |
| ARRIVE | 55,058 | 56,932 |
| JOINT | 56,078 | 57,293 |
| COUNT | 55,479 | 56,732 |
| LAG-JOINT | 55,058 | 56,932 |
| LAG-COUNT | 55,058 | 56,932 |
| RICH | 54,400 | 58,065 |
| RICH-COUNT | 54,887 | 57,418 |
| RICH-LAG-COUNT | 54,310 | 57,695 |
| BODY | 55,126 | 56,973 |

BA en %. Changement de décision vs LAST, JOINT : 278 et 279, +14 et +5 correctes nettes, bornes appariées −0,801 et −1,358 point, mêmes écarts contre LAG-JOINT. START/ARRIVE divergent sur 370 et 357 dates ; 865/875 dates ont les trois marques concordantes. JOINT diffère du code retardé sur 906/885 dates. L'information observable est donc distincte et modifie effectivement les décisions ; l'attribution du gain reste non établie. ARRIVE, LAG-JOINT et LAG-COUNT reproduisent exactement LAST dans les deux fenêtres. RICH-COUNT dégrade RICH en novembre-décembre (−9 correctes nettes) ; aucune preuve de gain additionnel. RICH ordinaire reste localement meilleur (58,065 %, +16 nettes, borne +0,210 contre LAST), mais perd en août-septembre ; parité exacte avec l'étude précédente, non découverte nouvelle.

Conclusion : ne pas retuner. Deux fenêtres exploratoires positives pour JOINT en point estimé mais aucune borne positive. CUT gelé 55,308 % descriptif seulement, dates et vecteurs non appariés. Aucun 60 % confirmé. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <2018H1> <2018Q3> <2018Q4> <2019H1>`. Aucun prix ou prédiction unitaire publié, réserve 2022–26 fermée.
