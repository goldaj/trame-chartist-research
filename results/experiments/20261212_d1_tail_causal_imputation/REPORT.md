# J+1 : prolonger fictivement la journée ne remplace pas sa clôture
1 826 dates communes 2017–21 ; même volume partiel, mêmes cibles et seuils. Les trois dernières heures de la journée à l'origine sont remplacées fictivement avant le décodage. La prolongation plate reproduit intégralement CENSOR à −3 h à 1e−12 près.

| Extension connaissant au plus la clôture 21 h UTC | BA | Corrections / dégradations vs plateau |
|---|---:|---:|
| Plateau, référence à −3 h | 51,174 % | — |
| Continuer les 3 derniers rendements | 51,589 % | 125/118 |
| Rejouer les rendements dans le sens opposé | 52,275 % | 121/103 |
| Répéter leur médiane 3 fois | 51,301 % | 112/111 |
| TWIN complet, information non disponible à −3 h | 54,521 % | 242/187 |

Les gains des trois bras vs plateau recouvrent zéro, y compris le meilleur point brut (miroir +1,101 point, IC mensuel apparié [−0,390 ; +2,591]). Ne pas remplacer CENSOR par le meilleur bras après coup. Pourquoi c'est différent de [TAIL-D1](../20261206_s3r_d1_tail/REPORT.md) : sa restauration utilise les vraies dernières heures ; ici les valeurs fictives sont calculables sans ces minutes mais ne captent pas la même information. 25 mutations de prix/volumes masqués n'affectent aucun des trois encodeurs. Garde UTC passée et aucune réserve.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, mêmes helpers TWIN/métriques que [l'audit d'ancre](../20261212_d1_anchor_path_sustained/REPORT.md).
