# H1-1072 · CONSENSUS ABSENT
Le découpage strict ferme **1 917 / 43 800 origines (4,38 %)** ; le consensus absent sans la condition de contribution exclusive en ferme 42 434 et le témoin déphasé 2 124. Le mot `021|210|102` produit le consensus absent `111` avec une contribution exclusive de chaque phrase. Le témoin à mêmes histogrammes n’y parvient pas. V1 a échoué à l’interprétation du fichier sans ajustement ; V2 corrige seulement la transcription, puis deux exécutions ont produit les mêmes métriques et les mêmes prévisions locales.
 
| Bras (TRAIN 2013–16) | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Consensus strict | 55,673 % |
| Consensus sans contribution exclusive | 55,709 % |
| Témoin à masque égal | 55,663 % |
| Durée seule | 55,661 % |
| Déphasage en durée seule | 55,670 % |
| Histogramme | 55,651 % |

Le candidat déplace 212 décisions face à CUT ; écart −0,042 point, IC apparié mensuel 95 % [−0,116 ; +0,033] point. Il ne bat pas non plus CUT avec 2015–16 (55,676 %) ou 2012–16 (55,390 %). Le faible écart face à durée seule est incertain. Aucun résultat à 60 %. Même cible, réserve fermée, aucun ordre. Comparer les contrôles d’alignement à fermetures appariées avant d’interpréter l’ordre.

`PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/consensusghost_h1_1072_v2.py /tmp/trame-h1072a` ; témoins, empreintes et données dans les fichiers associés. Cas et prix non publiés.
