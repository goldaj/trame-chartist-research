# D1-663 · KERNELBRAID — ressemblance simultanée dans deux fenêtres

| Décodeur | BA J+1 | Brier |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Produit, cap 256 | 53,656 % | 0,247604 |
| Additif, cap 256 | 53,665 % | 0,247441 |
| Produit, cap 96 | 53,919 % | 0,248146 |
| Additif, cap 96 | 52,037 % | 0,248349 |
| Noyau récent seul, cap 256 | 52,521 % | 0,248203 |
| Ridge des mêmes champs, cap 256 | 52,775 % | 0,247826 |

**Pas de gain directionnel.** Sur 1 826 jours, le produit à budget principal change 163 décisions (74 corrections, 89 dégradations) et se situe à −0,864 point de TWIN, intervalle par mois [−2,363 ; +0,650]. La différence produit/additif à même budget est −0,009 point, incertaine. Le Brier légèrement meilleur du bras additif ne convertit pas cet écart en gain de direction. Les caps sont des comparaisons de mémoire fixées à l'avance, pas une validation d'un modèle retenu après coup.

Les noyaux sont centrés et normalisés par TRAIN uniquement ; aucun score ne modifie les longueurs apprises. [Protocole](PROTOCOL.md), [agrégats](metrics.json), [outil](../../../research/token_grammar/kernelbraid_d1_663.py). Tests du centrage, fenêtre close et double replay exact ; 120 replis TWIN, aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/kernelbraid_d1_663.py daily663/a`.
