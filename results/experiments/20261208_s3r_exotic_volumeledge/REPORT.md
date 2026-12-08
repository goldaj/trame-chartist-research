# H1-714 VOLUMELEDGE — volume associé aux clôtures près des bords

**Aucun gain sur CUT.** Pondérer la proximité des bords par le volume minute donne 55,657 %, contre 55,571 % sans pondération et 55,714 % CUT. La différence par rapport aux témoins n'est pas établie après correction pour les comparaisons.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges seules | 55,648 % | 0,245597 | 490 / 521 |
| Volume décalé | 55,525 % | 0,245605 | 651 / 742 |
| Fréquence simple | 55,571 % | 0,245593 | 624 / 695 |
| Volume d'origine | 55,657 % | 0,245631 | 634 / 666 |

43 800 origines, 43 056 ajustées. Sur celles-ci, la pondération change 43 055 vecteurs et 865 décisions vis-à-vis de la fréquence simple. Delta vs CUT −0,058 point, IC mensuel 95 % [−0,198 ; +0,079] ; contre fréquence +0,085 [−0,050 ; +0,219] ; contre volume décalé +0,132 [+0,006 ; +0,259] mais borne inférieure corrigée −0,014 point. La totalité du volume d'une minute est associée à sa clôture pour le calcul, pas à l'emplacement réel des transactions. La normalisation par les extrêmes d'un fragment est calculée après sa fermeture et ne crée pas une lecture en temps réel à l'intérieur du fragment.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/volumeledge_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.volumeledge_h1 sortie`. Vérifié : invariance d'unité prix et volume, plage et volume nuls, maintien du volume total après permutation et mutation future. Deux replays exacts (19,53 et 19,67 s), JSON et prédictions privées. Aucun accès réserve 2022–26, ordres, rentabilité ou série individuelle publique.