# H+1 : combien de retournements faut-il pour gagner 4,286 points ?

[Protocole](PROTOCOL.md) · [Code](check.py). Les 43 800 origines de CUT 55,714 % réunissent deux classes de 21 289 et 22 511 cas, et 9 448 / 9 948 erreurs respectivement. Retourner une décision correcte coûte exactement le poids d'une correction dans la même classe. Pour minimiser le volume requis on peut, **a posteriori**, placer les corrections dans la classe la moins nombreuse et les nouvelles erreurs dans l'autre, tant que leurs stocks respectifs le permettent.

| Fraction exacte de retournements utiles | Minimum optimiste | % des 43 800 origines | Corrections / nouvelles erreurs | Approximation avec la même proportion de classes dans les deux groupes |
|---:|---:|---:|---:|---:|
| 55 % | 14 680 | 33,52 % | 8 074 / 6 606 | ≈18 771 |
| 60 % | 8 235 | 18,80 % | 4 941 / 3 294 | ≈9 386 |
| 65 % | 5 740 | 13,11 % | 3 731 / 2 009 | ≈6 257 |
| 75 % | 3 556 | 8,12 % | 2 667 / 889 | ≈3 754 |
| 100 % | 1 825 | 4,17 % | 1 825 / 0 | ≈1 877 |

Le ratio est fixé exactement par ligne et concerne les **seuls changements à CUT**, pas l'exactitude globale. L'approximation est continue (pas arrondie à un multiple du dénominateur). Ces nombres sont des seuils optimistes, **pas** des performances observées ni des seuils confirmatoires. Ils s'appliquent à l'action binaire « garder/inverser CUT », sans abstention et sur ce support. Le pool [figé](../20261211_valid_frozen_pool_bottleneck/REPORT.md) ne différait de CUT que sur 1 366 origines, donc échoue déjà au test de couverture même à 100 % de succès. Une nouvelle source peut cependant être utile en combinaison si elle apporte d'autres réparations ; compter les recoupements n'est pas le même calcul. Ne pas rejeter un pilote court pour sa taille lorsqu'il ne prétend tester que qualité/synchronisation de source.

Contrôle exact de la formule contre toutes les répartitions d'une mini-cohorte de 8 cas. Rejeu `python check.py` depuis la racine du repère épinglé, aucune ligne de prédiction publiée ni donnée réservée ouverte.