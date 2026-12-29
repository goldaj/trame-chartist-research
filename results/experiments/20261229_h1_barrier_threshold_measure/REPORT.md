# La pondération de longueur n'apporte pas de gain directionnel H+1

Protocole avant score `58e274a6983417cc1b429b170ee2bbfe0c064151`, correction de dépaquetage d'un diagnostic `213019a29019418056d6a985e9250d61ee5a0800` après arrêt sans sortie de score. L'exécution initiale a aussi trouvé /usr/bin/time absent, sans lancer le calcul ; mesure via time du shell ensuite. 16/16 SHA, 6 564 fixtures, 364 contrôles de préfixe, TRAIN 4 215, 1 335 TEST par fenêtre. Deux replays 4,131 et 4,079 s identiques SHA-256 `621f9dee65d79f3f5b2e853a21c1f0d2be31c236ac2926d4bd326b21a9856c21`. 40 scores, dont 24/24 BA du parent reproduites exactement, 16 nouveaux.

## 2019AugSep

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs RAW | vs uniforme ALL | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| COUNT | 55.268 | 4/0 | 0.078 | 0.000 | 0.000 | 0.000 |
| REAL-RAW | 54.460 | 2/9 | -0.944 | 0.000 | -0.800 | -0.744 |
| REAL-END | 54.968 | 2/2 | -0.278 | 0.216 | -0.146 | -0.228 |
| REAL-ALL | 54.968 | 2/2 | -0.278 | 0.216 | -0.146 | -0.228 |
| REAL-SHARED-NOM | 54.603 | 2/7 | -0.657 | -0.301 | -0.506 | -0.560 |
| REAL-SHARED-ALL | 54.811 | 0/2 | -0.298 | -0.110 | 0.000 | -0.298 |
| REAL-RAW-LENGTH-VOTE | 54.532 | 2/8 | -0.855 | 0.000 | -0.721 | -0.685 |
| REAL-LENGTH-NOM | 54.460 | 2/9 | -0.944 | 0.000 | -0.800 | -0.744 |
| REAL-LENGTH-VOTE | 54.532 | 2/8 | -0.855 | 0.000 | -0.721 | -0.685 |
| REAL-LENGTH-ALL | 54.968 | 2/2 | -0.278 | 0.216 | -0.146 | -0.228 |
| ROT-RAW | 54.768 | 4/7 | -0.581 | 0.000 | -0.581 | 0.000 |
| ROT-END | 54.968 | 2/2 | -0.216 | -0.103 | -0.216 | 0.000 |
| ROT-ALL | 54.968 | 2/2 | -0.216 | -0.103 | -0.216 | 0.000 |
| ROT-SHARED-NOM | 54.896 | 2/3 | -0.310 | -0.316 | -0.310 | 0.000 |
| ROT-SHARED-ALL | 54.954 | 0/0 | 0.000 | -0.212 | 0.000 | 0.000 |
| ROT-RAW-LENGTH-VOTE | 54.768 | 4/7 | -0.581 | 0.000 | -0.581 | 0.000 |
| ROT-LENGTH-NOM | 54.768 | 4/7 | -0.581 | 0.000 | -0.581 | 0.000 |
| ROT-LENGTH-VOTE | 54.768 | 4/7 | -0.581 | 0.000 | -0.581 | 0.000 |
| ROT-LENGTH-ALL | 54.968 | 2/2 | -0.216 | -0.103 | -0.216 | 0.000 |

Diagnostics REAL/ROT : {"2":{"extraInterior":17,"gateConflict":1,"lengthFitChanges":14,"multi":226,"nominalFitChanges":14,"zeroMass":0},"3":{"extraInterior":20,"gateConflict":2,"lengthFitChanges":16,"multi":312,"nominalFitChanges":16,"zeroMass":0}}. Aucun code isolé à masse nulle sur ces fenêtres ; fixture contraire vérifiée.

## 2019NovDec

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs RAW | vs uniforme ALL | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| COUNT | 57.022 | 1/1 | -0.149 | 0.000 | 0.000 | 0.000 |
| REAL-RAW | 56.895 | 10/12 | -0.621 | 0.000 | -0.785 | -0.366 |
| REAL-END | 56.585 | 3/9 | -0.856 | -0.696 | -1.004 | -0.600 |
| REAL-ALL | 56.585 | 3/9 | -0.856 | -0.696 | -1.004 | -0.600 |
| REAL-SHARED-NOM | 57.253 | 6/3 | -0.079 | -0.159 | 0.000 | -0.151 |
| REAL-SHARED-ALL | 57.101 | 3/2 | -0.219 | -0.368 | 0.000 | -0.299 |
| REAL-RAW-LENGTH-VOTE | 56.819 | 9/12 | -0.673 | -0.227 | -0.826 | -0.366 |
| REAL-LENGTH-NOM | 56.895 | 10/12 | -0.621 | 0.000 | -0.785 | -0.366 |
| REAL-LENGTH-VOTE | 56.819 | 9/12 | -0.673 | -0.227 | -0.826 | -0.366 |
| REAL-LENGTH-ALL | 56.585 | 3/9 | -0.856 | -0.696 | -1.004 | -0.600 |
| ROT-RAW | 56.819 | 9/12 | -0.704 | 0.000 | -0.942 | 0.000 |
| ROT-END | 56.806 | 3/6 | -0.525 | -0.407 | -0.748 | 0.000 |
| ROT-ALL | 56.806 | 3/6 | -0.525 | -0.407 | -0.748 | 0.000 |
| ROT-SHARED-NOM | 57.251 | 5/2 | -0.002 | -0.086 | -0.142 | 0.000 |
| ROT-SHARED-ALL | 57.172 | 2/0 | 0.000 | -0.180 | 0.000 | 0.000 |
| ROT-RAW-LENGTH-VOTE | 56.743 | 8/12 | -0.770 | -0.227 | -0.984 | 0.000 |
| ROT-LENGTH-NOM | 56.819 | 9/12 | -0.704 | 0.000 | -0.942 | 0.000 |
| ROT-LENGTH-VOTE | 56.743 | 8/12 | -0.770 | -0.227 | -0.984 | 0.000 |
| ROT-LENGTH-ALL | 56.806 | 3/6 | -0.525 | -0.407 | -0.748 | 0.000 |

Diagnostics REAL/ROT : {"2":{"extraInterior":13,"gateConflict":1,"lengthFitChanges":23,"multi":253,"nominalFitChanges":23,"zeroMass":0},"3":{"extraInterior":16,"gateConflict":2,"lengthFitChanges":22,"multi":308,"nominalFitChanges":22,"zeroMass":0}}. Aucun code isolé à masse nulle sur ces fenêtres ; fixture contraire vérifiée.

Le fit longueur modifie les choix nominaux par rapport à la table uniforme sur 14/23 origines REAL et 16/22 ROT ; c'est exactement le nombre de différences de la table nominale originale. Les scores LENGTH-NOM sont identiques à RAW, les scores LENGTH-VOTE à RAW-LENGTH-VOTE et LENGTH-ALL à ALL, pour les quatre couples lecture/fenêtre ; égalité de scores ne suffit pas à affirmer une égalité décision par décision. REAL-LENGTH-VOTE 54,532 % et 56,819 %, versus LAST 54,954 % et 57,019 %, respectivement 2R8D et 9R12D. Bornes négatives vs LAST et ROT. L'unanimité améliore RAW sur la première fenêtre (borne +0,216 pp), pas LAST ; la largeur pondérée ne transporte pas. Le meilleur score de l'ensemble reste un bras partagé parent, 57,253 %, aucun bras nouveau à 60 %. Ni nouvelle information non redondante ni amélioration confirmatoire. Pas de promotion, CUT non apparié descriptif, réserve fermée.

Rejouer `python run.py trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J` sur les archives qualifiées. Aucune donnée brute publiée.
