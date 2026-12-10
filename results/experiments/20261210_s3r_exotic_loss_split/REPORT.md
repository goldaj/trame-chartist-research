# H1-1070 · Optima médians et minimax incompatibles

L’absence de minimum commun ferme **647 fenêtres sur 43 800 origines** (1,48 %), dont 402 satisfont la version exigeant un optimum unique de chaque côté. Le témoin qui tranche les égalités en prenant systématiquement la première coupe ferme 38 414 fenêtres ; la plupart de ces désaccords n’ont donc pas la même signification. **55,654 % contre 55,714 % CUT et 55,656 % à durée seule.** Delta contre CUT −0,060 point, IC95 % par blocs mensuels [−0,124 ; +0,007]. La nouveauté de frontière ne se traduit pas par une amélioration.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/losssplit_h1_1070.py) · [Métriques](metrics.json) · [Banc synthétique](../20261210_gram_l1_linf_splits/REPORT.md). Deux exécutions identiques, cas privés, réserve fermée. Commande : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/losssplit_h1_1070.py experiments-local/losssplit_h1_1070/a`.
