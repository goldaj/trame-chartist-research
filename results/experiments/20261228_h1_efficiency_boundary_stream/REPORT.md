# Frontière causale par efficacité — transfert H+1
Protocole 5c336081ebafae248702f9e66b410dd38c25fa14. 19683 couples mot/règle, 157464 vérifications préfixe et réflexion, 8749 TRAIN, deux DEV 1453 heures, 8 ajustements et 16 évaluations. Reset aux trous d'horloge seulement. Aucun téléchargement.
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| AGE | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| LENGTH | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| EMIT | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| JOINT | 54,372 % | 56,349 % | 98 / 87 | -1,413 / -1,691 |
| FIXED | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| HIGH | 54,506 % | 56,662 % | 34 / 72 | -1,097 / -1,237 |
| LAG | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |

**Conclusion.** LOW/FIXED/HIGH émettent respectivement 355/363/473 puis 377/363/445 mots entre première et dernière origine. Les champs JOINT divergent de FIXED dans 1341/1352 cas, de HIGH1450/1450, du retard319/348. Pourtant AGE, LENGTH, EMIT, FIXED, LAG reproduisent exactement LAST dans les deux DEV ; JOINT 54,372/56,349 % vs LAST54,907/57,060, −10/−11 prévisions nettes, bornes −1,413/−1,691 pp. HIGH perd aussi. Les frontières sont véritablement différentes et causales mais aucun gain de prévision confirmé. Le résultat prolonge l'échec du transfert J+1. Aucun 60 %, aucun retuning. CUT gelé non apparié. 
 
Agrégats par classe, scores NLL et comparaisons dans metrics.json. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs nommés YYYY-MM.json et SHA-256 du code. Recherche personnelle historique uniquement, aucune donnée brute, décision individuelle, ni poids publiés ; réserve fermée.
