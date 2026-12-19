# Dépasser 60 % en point ne suffirait pas à confirmer TRAME
[Protocole](PROTOCOL.md) · [Code](sizing.js), double exécution identique. Ce tableau donne le nombre de dates d'évaluation pour une puissance approximative de 80 % sous les scénarios explicités. `D` multiplie la variance ; ce ne sont pas des estimations de sa valeur réelle.

| BA réelle supposée | Groupes 50/50, D=1 | Groupes 65/35, D=1 | Groupes 50/50, D=2 | Groupes 65/35, D=2 |
|---|---:|---:|---:|---:|
| 62 % | 3642 | 4002 | 7284 | 8004 |
| 63 % | 1602 | 1760 | 3203 | 3520 |
| 65 % | 563 | 619 | 1126 | 1237 |

Avec 62 % vrais et deux classes équilibrées, même sans inflation de variance, il faudrait environ 3 600 observations. En journalier, ce n'est pas le même ordre de grandeur qu'en horaire. La variance de la BA estimée est approximée par `D·p·(1−p)/(4·q·(1−q)·N)` sous l'hypothèse des deux rappels égaux. Un vrai 60 % est sur la frontière, pas un scénario à 80 % de puissance. Ce calcul ne qualifie ni l'indépendance du calendrier ni la stabilité du modèle ; modèles comparés, horizons multiples, dérive, et choix du bloc peuvent accroître le besoin. Il ne justifie ni d'ouvrir la réserve ni de recalculer la borne chaque jour jusqu'à ce qu'elle passe.