# J+1 : réintroduire le sens de la séance ne sauve pas les analogues
Même bac et 1 826 dates, 16 mois distincts par vote. Le pari lexicographique change l'ensemble de voisins sur 1 813 jours (99,29 %) : il élimine les 12 935 voisins de signe différent parmi 29 216 du pont seul. Aucun recours au signe différent nécessaire dans la variante lexicographique. Cela démontre une ablation effective, pas sa valeur directionnelle.

| Voisinage | BA | Corrections / dégradations vs TWIN |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Pont sans dérive | 51,445 % | 210/262 |
| Pont avec préférence pour le même signe réalisé | 51,783 % | 204/252 |
| Dérive seule | 52,572 % | 223/257 |

Pont + signe vs pont seul : +0,339 point sur 364 désaccords, IC mensuel apparié [−1,524 ; +2,048]. Vs TWIN : −2,737 points [−5,103 ; −0,498]. Dérive seule plus haute mais sous TWIN, pas de promotion. [La collision est réelle](../20261212_gram_analog_drift_alias/REPORT.md), la supprimer ne suffit pas à choisir des voisins informatifs. La préférence ne lit que le sens de la séance close, le mouvement de demain a été laissé hors encodeur ; 25 mutations de futures clôtures et garde UTC réussies. Réserve fermée.

Rejouer `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, mêmes sources et dépendances que [l'essai original](../20261212_d1_month_distinct_analogs/REPORT.md).
