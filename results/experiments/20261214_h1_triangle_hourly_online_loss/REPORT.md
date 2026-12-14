# H+1 : routeur de Brier libre de changer chaque heure

| Bras (TRAIN 2017–19) | 2020, 8 734 h | 2021, 8 694 h |
|---|---:|---:|
| CUT local | 56,816 % | 53,848 % |
| Triangle natif fixe | 56,941 % | 53,733 % |
| Triangle synthétique fixe | 56,879 % | 53,596 % |
| Retardé fixe | 56,851 % | 53,685 % |
| Routeur 168 h | 56,943 % | 53,642 % |
| Routeur 672 h | 56,941 % | 53,630 % |

Le routeur peut changer à chaque heure (540/498 bascules pour 168 h, 245/167 pour 672 h, repli inclus) et ne gagne pas sur les deux périodes. À 168 h : 42 corrections/31 dommages en 2020, 33/51 en 2021. La borne basse de gain du bras 672 h est +0,013 pt en 2020 mais −0,381 pt en 2021. Le Brier est meilleur que CUT pour les deux périodes ; cela n’implique pas que le changement de direction soit plus juste. Ni preuve indépendante ni score 60 %. Aucun ajustement d’expert, aucune ouverture de réserve. Mêmes quatre fichiers épinglés que `20261214_h1_kraken_native_triangle_heads`.
