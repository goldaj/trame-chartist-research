# H1-1279 · Réseau plus large et plus long sur la même grammaire M1

| Largeur | 8 passes | 32 passes |
|---|---:|---:|
| 8 | 54,859 % | 55,526 % |
| 32 | 55,378 % | **55,536 %** |

Prolonger l’apprentissage et agrandir la couche remonte le score dans cette grille, mais le grand/long reste sous **CUT 55,714 %**, −0,179 point (IC95 % par mois [−0,346 ; −0,021], avant correction globale d’exploration). Le linéaire complet atteint **55,631 %**, l’ancien petit boosting long sur la même grammaire **55,659 %**. Le MLP grand/long sur durée seule (55,622 %) ou bloc grossier (55,606 %) fait mieux que sur le token enrichi. Ce test n’exclut pas les autres architectures ; il change le décodeur, pas la grammaire canonique.

34 667 TRAIN, 43 800 origines horaires communes, 14 299 fermetures. Même information M1, descripteurs et cibles. Deux relectures CPU mono-fil identiques, 27,7 et 26,2 s murales ; scikit-learn 1.8.0. `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/m1_hidden_area_mlp_h1_1279.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/m1_hidden_area_mlp_h1_1279.py). Pas de sélection ni accès à la réserve.
