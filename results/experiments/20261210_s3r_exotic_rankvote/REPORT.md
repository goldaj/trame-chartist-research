# H1-951 · RANKVOTE
Trois champs (corps absolu relatif, amplitude relative et volume) votent pour comparer deux bougies. Le [triangle majoritaire](../20261210_gram_rankvote/REPORT.md) sur trois bougies déclenche la frontière. 14 132 fermetures sur 43 800 origines, mais seulement 17 décisions changées pour la variante principale.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| RANKVOTE, entraînement long | 55,703 % |
| Sans orientation, mêmes fermetures | 55,705 % |
| Réordonnancement pair–impair du bloc achevé | 55,708 % |
| Volume contemporain, fermetures communes | 55,718 % |
| Volume décalé, fermetures communes | 55,714 % |

IC primaire [−0,029 ; +0,005] point, pas de gain établi. Les fermetures communes comptent 8 613 origines ; dans le JSON, `fixed` désigne le bloc réordonné, non une coupure fixe ou un flux autonome. Toutes ses bougies sont disponibles à l'origine mais leur chronologie est modifiée pour former le témoin. Brier principal 0,24564118 vs 0,24564200. Deux exécutions identiques, réserve fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/rankvote_h1_951.py /tmp/rankvote951`.
