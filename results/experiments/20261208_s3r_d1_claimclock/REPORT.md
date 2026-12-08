# D1-375 · CLAIMCLOCK : une confirmation plus rapide ne rend pas la clause prédictive

L’impulsion émet une hypothèse signée que la première bougie admissible suivante valide ou rejette, au plus tard dans les trois heures. Sur 1 706 fenêtres ajustables, 5 323 clauses se ferment : 43,8 % validées, 53,6 % rejetées et 2,7 % expirées. Le délai moyen est de 1,14 heure contre trois pour le témoin fixe. Un fragment demeure ouvert dans 20,3 % des fenêtres, contre 38,2 % pour la règle fixe. Les deux découpages n’ont donc pas la même durée ni la même fréquence ; le témoin permuté contrôle l’ordre avec le même parseur, pas une durée identique.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Confirmation à l’arrivée du volume | 52,410 % | 0,247896 |
| Décision à trois heures | 53,614 % | 0,247587 |
| Confirmation avec volume permuté | 52,309 % | 0,247745 |
| Marges simples | 52,707 % | 0,247774 |

La règle adaptative ne se distingue pas du volume permuté (+0,101 point, IC apparié mensuel [−0,974 ; +1,141]) et reste derrière TWIN (−2,111 points, IC [−3,455 ; −0,843]). L’heure de confirmation porte donc une information sur la segmentation, pas de gain directionnel démontré ici.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/claimclock_d1.py), [agrégats](metrics.json). Deux répliques identiques ; clauses ouvertes, fermeture et non-réécriture vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/claimclock_d1.py daily375/a`. Réserve fermée ; pas de sortie par origine.
