# Étendue relative par unité de volume — transfert H+1
Protocole 0ff8e2f3c28a4dd2bd75c3878d28e42580d9bdd4. 4096 fixtures, 8749 TRAIN, deux DEV 1453 heures, 8 ajustements et 16 évaluations. Aucun ratio inconnu en DEV ; aucune abstention. Pas de nouvelle archive.
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| RANGE | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| VOLUME | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| PAIR | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| RATIO | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| JOINT | 54,765 % | 56,918 % | 4 / 10 | -0,362 / -0,497 |
| ROT | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| LAG | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |

**Conclusion.** Six variantes RANGE/VOLUME/PAIR/RATIO/ROT/LAG exactement identiques à LAST en décisions. Les 16 états JOINT changent 4 puis 10 décisions et perdent deux prévisions nettes dans chaque fenêtre. RATIO diffère de ROT sur 655/674 symboles et de LAG sur 587/579, mais les décisions restent identiques. La non-redondance structurelle démontrée dans le diagnostic précédent n'apporte donc pas de gain directionnel ; aucun transfert H+1 de l'avantage J+1 local. Aucun 60 % confirmé, aucun retuning. CUT gelé non apparié. Étendue / volume n'est pas un impact de marché directement mesuré.
 
Agrégats par classe, scores NLL et comparaisons dans metrics.json. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs nommés YYYY-MM.json et SHA-256 du code. Recherche personnelle historique uniquement, aucune donnée brute, décision individuelle, ni poids publiés ; réserve fermée.
