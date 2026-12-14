# J+1 — Le faux confort de l’oracle calendaire

Sur 1 826 origines, TWIN conserve **54,521 %** de précision équilibrée. On laisse un oracle, qui a déjà vu les vraies directions, choisir dans quelles cellules il inverse toutes les décisions. Voici ce que changent deux contrôles :

| Cellules | Sans contrainte | ≥2 cas de chaque classe | ≥2 cas et amélioration des deux classes |
|---|---:|---:|---:|
| Jour de semaine | 54,521 % | 54,521 % | 54,521 % |
| + mois | 57,929 % | 57,929 % | 55,351 % |
| + rang de semaine du mois | 69,879 % | 61,937 % | **57,089 %** |

Avec le simple mois, l’oracle libre gagne 9,66 points de rappel en hausse mais perd 2,85 points en baisse. Pour le calendrier détaillé, 165 cellules sont profitables sans règle, 80 après le minimum par classe, mais seulement 13 en exigeant un gain dans les deux classes. Le meilleur témoin décalé à règles strictes est **57,250 %** : aucun avantage discriminant. Même avec le minimum par classe seul, les calendriers décalés dépassent 60 % en médiane (62,064 %).

Ces conditions définissent seulement un scénario de correction cellule par cellule, pas un plafond pour toutes les règles ni une preuve de généralisation. Les 31 rotations conservent classe et correction ensemble dans chaque strate et restent descriptives. Précontrôle UTC (trois cas, dont deux transitions DST) réussi ; aucun fit, aucun score de prévision nouveau, réserve fermée.

Gel `55f787365a26ddeb7cfca4e674b3112aef092287`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py CHEMIN_PRÉVISIONS_TWIN_GELÉES`. L'entrée gelée n'est pas publiée.
