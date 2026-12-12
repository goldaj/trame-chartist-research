# J+1 : le prix de départ explique une partie, pas tout l'avantage du plein
1 826 jours canoniques, prédictions déjà gelées : TWIN complet **54,521 %**, censuré −3 h **51,174 %**, écart **+3,347 points**. Décomposition du même écart avec les mêmes labels et dénominateurs :

| Marque descriptive | Groupe de chemin cible | Jours | Contribution à l'écart (points de BA) |
|---|---|---:|---:|
| Clôture exacte | Soutenu à +6/+12/+18h | 1 008 | +3,237 |
| Clôture exacte | Non soutenu | 814 | +0,169 |
| Médiane des trois dernières clôtures | Soutenu | 965 | +1,127 |
| Médiane des trois dernières clôtures | Non soutenu, signe final commun | 763 | +1,178 |
| Médiane des trois dernières clôtures | Signe final du groupe opposé au canonique | 96 | +1,102 |

Égalités : −0,059 point dans chaque décomposition. Parmi les 96 jours dont le signe dépend de la marque, le plein corrige 23 erreurs et en ajoute trois, contribution +1,102 [ +0,611 ; +1,641 ], environ un tiers de l'avantage final. À H+1 ce groupe apporte [plus que tout l'avantage](../20261212_h1_anchor_path_sustained/REPORT.md), ce qui aide à distinguer les deux mécanismes. Au J+1, 2,245 points supplémentaires subsistent sur le reste de la cohorte (avec les dénominateurs fixes). Aucun des deux groupes gardant le signe sous la médiane ne présente seul un IC positif, et la médiane ne représente toujours pas le milieu du carnet. Complète [ANCHORMARK-D1](../20261206_s3r_d1_anchormark/REPORT.md), sans modifier la cible ni tirer de causalité.

**Groupes définis après la cible, non disponibles pour la prévision.** Clôtures UTC vérifiées par la fixture indépendante et par l'égalité des labels à l'archive CENSOR-D1. Aucun nouvel ajustement, aucune réserve. Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, mêmes helpers TWIN/métriques que [l'essai antérieur](../20261212_d1_analog_drift_separation/REPORT.md).
