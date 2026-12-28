# Ordre des extrêmes prix-volume — transfert H+1
Protocole ce830d7a3be611e9ef9ab1bf778eedee1d13e35e. 6561 fixtures, 8749 TRAIN, deux DEV 1453 heures, 8 ajustements et 16 évaluations. Pas de nouvelle archive.
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| RANK | 55,204 % | 57,559 % | 134 / 139 | -1,021 / -0,721 |
| V-AGE | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| ORDER | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| AFTER | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| JOINT | 54,084 % | 56,037 % | 116 / 139 | -2,185 / -2,258 |
| ROT | 52,897 % | 55,463 % | 111 / 132 | -3,174 / -2,766 |
| LAG | 55,293 % | 54,637 % | 141 / 151 | -1,084 / -3,724 |

**Conclusion.** V-AGE, ORDER et AFTER reproduisent exactement LAST dans les deux fenêtres malgré respectivement 16, 16 et 6 états TRAIN distincts. JOINT perd 12 puis 15 prévisions nettes, bornes delta −2,185/−2,258 pp. ROT change 978/1016 symboles JOINT malgré prix et contenu des volumes inchangés, mais n'établit aucun effet prédictif ; LAG change 808/801 symboles. Le gain local AFTER J+1 2017 ne se transporte donc ni dans le temps J+1 ni dans ce lot H+1. RANK est le témoin précédemment testé. Aucun 60 % confirmé, aucun retuning. CUT gelé non apparié. Les extrêmes sont des clôtures, aucune chronologie intrajournalière inventée.

Agrégats par classe, scores NLL et comparaisons dans metrics.json. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs nommés YYYY-MM.json et SHA-256 du code. Recherche personnelle historique uniquement, aucune donnée brute, décision individuelle, ni poids publiés ; réserve fermée.
