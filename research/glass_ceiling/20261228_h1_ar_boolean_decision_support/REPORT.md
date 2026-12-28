# Support de décision booléen des projections autorégressives — H+1
Protocole 7eb5685aac3a3f97b3078678d1c5830b935da4b5. **3125 fixtures entières**, reproduction du fit TRAIN de c782ea5a44623482f5af12803bba3649a7b861aa sans changement de modèle, examen de tous les mots binaires possibles. Le témoin LAST est inversion du signe courant.
 
| Modèle | Mots possibles | Mots présents TRAIN | Mots différents de LAST (tous possibles) | Changements TRAIN | Changements DEV 1/2 |
|---|---:|---:|---:|---:|---:|
| AR1 | 2 | 2 | 0 | 0 | 0/0 |
| AR3 | 8 | 8 | 0 | 0 | 0/0 |
| AR8 | 256 | 256 | 0 | 0 | 0/0 |
| BAL3 | 8 | 8 | 0 | 0 | 0/0 |
| BAL8 | 256 | 256 | 0 | 0 | 0/0 |
| AR8-REV | 256 | 256 | 128 | 4453 | 715/709 |

**Conclusion structurelle :** AR1/3/8 et BAL3/8 n'ont **aucune** décision différente de LAST pour l'intégralité des mots possibles, pas seulement sur les dates observées. Les 256 mots de longueur 8 étaient aussi tous présents en TRAIN. Avec ces coefficients gelés et seuil, une nouvelle année ne pourra pas faire apparaître un nombre de décisions différent de LAST : le modèle ne fait que modifier les probabilités. Un nouvel ajustement ou logique de décision pourrait évidemment modifier ce constat ; ne pas en faire une impossibilité de toute mémoire. AR8-REV diffère sur128/256 mots et reproduit les agrégats 715/709 changements DEV déjà documentés.
 
Preuve du test de dominance : pour marge b+w0 x0+Σw_i x_i, i≥1, le min/max du terme restant est somme des min(0,w_i) / max(0,w_i). L'inversion du premier signe est identique sur le cube si marge minimale à x0=0 >0 et maximale à x0=1 ≤0. Ces conditions sont nécessaires car les extrêmes sont atteignables par mots binaires, et suffisantes par bornes. La persistance se vérifie symétriquement. Les égalités suivent le seuil strict >0. Le test de coins et l'énumération des mots concordent ici, sans publication des paramètres.
 
Ce diagnostic permet de dédupliquer les grammaires décisionnelles à partir d'une signature complète sur alphabet fini avant multiplication des backtests. Il ne faut toutefois pas dédupliquer les distributions si l'objectif est la calibration ou la NLL. Pas de nouveau score de marché ; aucun fit différent. Sources natives Bitstamp épinglées, aucun téléchargement. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, marge ou poids ajusté publié. Reproduction `python run.py` avec mêmes quatre dossiers d'archives. Réserve fermée.
