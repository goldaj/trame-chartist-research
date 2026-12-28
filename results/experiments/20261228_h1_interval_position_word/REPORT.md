# Mot de position de la clôture dans les enveloppes antérieures — H+1
Protocole 0c4bf5d4ff3d26071704f85486a944d06de8400d. 6480 fixtures, 8749 TRAIN, deux DEV de 1453 heures, 8 ajustements et 16 évaluations. Pas de nouvelle archive.
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| RANK | 55,204 % | 57,559 % | 134 / 139 | -1,021 / -0,721 |
| COUNT | 55,187 % | 58,093 % | 232 / 231 | -1,499 / -0,610 |
| SIDE | 55,202 % | 57,318 % | 23 / 24 | -0,157 / -0,261 |
| RUN | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| JOINT | 54,849 % | 57,951 % | 285 / 261 | -1,894 / -0,987 |
| ROT | 54,405 % | 58,087 % | 277 / 259 | -2,389 / -0,792 |
| LAG | 55,438 % | 57,004 % | 146 / 148 | -0,761 / -1,357 |

**Conclusion.** COUNT ajoute 4 puis 15 prévisions correctes nettes face à LAST (BA +0,280/+1,033 pp), mais les deux bornes restent négatives et le premier lot ne dépasse presque pas RANK. SIDE +5/+4 nettes, bornes négatives également. JOINT perd une prévision puis en gagne 13 ; le témoin ROT égale pratiquement COUNT au deuxième lot et gagne lui aussi 15 prévisions nettes face à LAST ; aucun avantage d'ordre défendable. Seuls 68/55 symboles JOINT changent sous ROT, contre 1267/1255 sous LAG. RUN occupe 16 états TRAIN mais reproduit exactement LAST dans les deux DEV. Pas de gain confirmé, aucun 60 %, aucun retuning. CUT gelé 55,308 % sur d'autres dates, non apparié. Les intervalles sont des enveloppes de bougies, pas un trajet observé.

Agrégats par classe, scores NLL et comparaisons dans metrics.json. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs nommés YYYY-MM.json et SHA-256 du code. Recherche personnelle historique uniquement, aucune donnée brute, décision individuelle ni poids publiés ; réserve fermée.
