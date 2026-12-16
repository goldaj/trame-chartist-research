# VALID — Apprendre après chaque clôture : signal de fraîcheur, pas preuve de meilleure direction

| Retour immédiat moins le même essai retardé de 7 jours, direction en points | 2020 | 2021 |
|---|---:|---:|
| H+1 vote minute | −0,172 | −0,194 |
| H+1 vote 5 minutes | −0,041 | −0,136 |
| H+1 déplacement des demi-heures | +0,124 | +0,063 |
| J+1 vote au volume relatif | +1,099 | +0,281 |
| Sélecteur H+1 | +0,066 | +0,516 |
| Sélecteur J+1 | +0,066 | −0,575 |

Sur **six mécanismes et deux années**, le retour immédiat améliore le point estimé face au retard dans **7/12** comparaisons de direction, et dans **7/12** de Brier. Trois mécanismes ont un gain de direction contre le retard dans les deux lots, aucun de ces trois n’améliore de manière établie la direction contre CUT/TWIN dans les deux années. Le déplacement obtient bien deux points estimés légèrement positifs face à CUT (+0,048 et +0,016 point), sans preuve. Brier : aucun mécanisme ne bat son repère natif dans les deux lots. Les douze comparaisons ne sont pas douze échantillons indépendants : plusieurs utilisent exactement les mêmes cibles.

Comparé au correcteur **figé**, le retour immédiat améliore le Brier des trois représentations horaires en 2021, mais aucun de leurs intervalles de direction immédiat–retard ne s’écarte de zéro en 2020 ou 2021. Hors de ce panel, un [premier sélecteur quotidien](../20261215_valid_d1_fresh_selector_paired_blocks/REPORT.md) a montré +2,46 points contre le retard en 2021 [+0,81 ; +4,17], toujours à −0,08 point de TWIN. Ces résultats distinguent une vraie sensibilité au retard dans certains cas d’une amélioration durable du prochain signe.

**Choix de méthode :** conserver la boucle « prédire → noter → seulement ensuite apprendre » comme branche d’évaluation. Garder retard, figé et repère natif en comparaison. Ne pas la promouvoir comme stratégie directionnelle ni additionner des gains qui réutilisent les mêmes dates. La suite utile serait un seul protocole apparié sur une famille distincte et une évaluation indépendante préspécifiée lorsqu’elle est permise. Aucune réserve ni nouvelle donnée ouverte ici.

[Trois résolutions H+1](../20261216_h1_three_resolutions_feedback/REPORT.md) · [Volume relatif J+1](../20261216_d1_relative_volume_rank_feedback/REPORT.md) · [Routeur H+1](../20261216_valid_h1_feedback_rolling_router/REPORT.md) · [Routeur J+1](../20261216_valid_j1_expert_feedback_sign_router/REPORT.md) · [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json).
