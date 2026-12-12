# H+1 : mouvement par volume, aucun gain sur CUT
35 040 heures 2018–21, 35 039 admissibles pour chaque bras. Les 12 bars de 5 minutes sont agrégés de M1 et s'arrêtent cinq minutes avant l'origine. Un décalage circulaire du volume modifie le token de toutes les heures admissibles (le couplage prix–volume change, ses marges non).

| Variante | BA | Corrections / dégradations |
|---|---:|---:|
| CUT | 56,282 % | — |
| Part du mouvement moins part du volume, par sens | 56,240 % | 88/103 |
| Parts du mouvement seul | 56,182 % | 53/88 |
| Parts du volume seul | 56,207 % | 92/118 |
| Résidu avec volume décalé dans la fenêtre | 56,237 % | 71/87 |

Delta primaire −0,042 point (IC mensuel apparié [−0,113 ; +0,026]). Le candidat ne se détache pas du témoin à couplage cassé ; Brier brut 0,244885 vs 0,244899, pas de gain directionnel. Ce n'est pas l'impact causal de l'ordre ni un sens initiateur. Tests d'échelle et 25 mutations postérieures au paquet sans effet ; réserve fermée.

Rejouer depuis le bac `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` ; [lecteur M1 épinglé](../20261212_h1_inside_ladder_fast_clock/check.py) renommé `m1_input.py`, mêmes dépendances/commande d'horloge que ce pilote. Aucune valeur par origine publiée.
