# H1 · Le modèle ne sait pas sélectionner les fractures à corriger

Ajustement une fois sur 2 017 fractures exactes 2020, mesure sur **8 760 cibles 2021**, dont 1 661 fractures. Toutes les autres origines gardent CUT. Les trois correcteurs utilisent le même masque et la même pénalisation.

| Correcteur | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT seul | **53,807 %** | 0 / 0 |
| Niveaux 5m/H1 et confiance CUT | 53,536 % | 114 / 137 |
| Avec âge et pas de coupure | 53,535 % | 127 / 150 |
| Avec la fracture exacte | 53,529 % | 126 / 150 |

Enrichir la description de la fracture n’aide pas : **−0,279 point** pour le bras complet contre CUT ; intervalle apparié par semaines **[−0,655 ; +0,153]** point. Seulement **45,65 %** des modifications y sont justes (126/276). Le [plafond de 62,426 %](../20261213_h1_multiscale_threshold_quantizer/REPORT.md) supposait la correction idéale de toutes les erreurs accessibles ; ce test montre l’écart entre couverture et sélection, pas un score près de 60 %. Ne pas retoucher les seuils sur ce même lot. Réserve fermée ; aucun prix, poids ni résultat par heure publié. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).