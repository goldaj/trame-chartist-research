# H1-1068 · Répétition à insertion unique

La fermeture stricte vaut **6 145 fenêtres sur 43 800 origines** (14,0 %), contre 16 280 suppressions intérieures valides sans exigence d’unicité et 9 588 répétitions exactes. **55,655 % contre 55,714 % CUT et 55,683 % sans le symbole inséré.** Au TRAIN court fixé, l’ablation atteint 55,727 %, mais elle reste à 55,683 % sur le TRAIN primaire et le candidat n’aide pas. Delta candidat contre CUT −0,059 point, IC95 % par blocs mensuels [−0,131 ; +0,008]. Pas de gain établi.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/insecho_h1_1068.py) · [Métriques](metrics.json) · [Banc synthétique](../20261210_gram_unique_insertion_echo/REPORT.md). Deux exécutions identiques, cas privés, réserve fermée. Commande : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/insecho_h1_1068.py experiments-local/insecho_h1_1068/a`.
