# H+1 : l’ADS ne relève pas le classement des corrections

Les **3 510** désaccords éligibles de TRAIN 2020 et **3 382** de suivi 2021 sont conservés. Bilan sur 8 759 origines :

| Routeur | Précision équilibrée | AUC des erreurs | Réparations / dégâts |
|---|---:|---:|---:|
| CUT sans bascule | 53,813 % | – | 0/0 |
| Contexte Kraken + CUT | 53,484 % | 0,507 | 17/46 |
| Contexte + âges ADS | 53,472 % | 0,499 | 18/48 |
| Contexte + âges + valeurs ADS | 53,472 % | 0,499 | 18/48 |

Le modèle complet est sous le P5 de son placebo apparié (53,655 %, médiane 53,792 %). Le calendrier et les valeurs ne distinguent pas les bonnes bascules dans ce montage. Ne pas réoptimiser le seuil avec ces réponses. Le test ne tranche pas sur les formes non testées, mais réfute l’ajout linéaire de ces états au routeur actuel. Rejouer avec les [entrées du routeur conjoint](../20261214_valid_h1_joint_context_router/REPORT.md), suivies du [panel ADS d’époque](../20261214_world_ads_pre2022_last_readings/REPORT.md). Empreintes contrôlées, réserve fermée.