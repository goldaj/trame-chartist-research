# J+1 · Plus de TRAIN n’a pas stabilisé la parité

À MONITOR 2020 strictement inchangé (365 jours, 357 avec les deux actifs), **87 → 146 jours** de TRAIN abaissent la précision équilibrée de **55,44 % à 51,62 %**, contre **56,83 % TWIN**. Sur les 357 jours communs : **55,78 % → 51,86 %**, TWIN **57,23 %**. L’extension fait 37 réparations pour 52 nouvelles erreurs vs le TRAIN court, sur 89 décisions différentes. La borne inférieure unilatérale à 95 % par bootstrap mensuel est de −9,33 points pour l’écart d’extension ; quantile supérieur 95 % : +1,58 point.

Sans parité, le témoin histogramme s’améliore de **55,19 % à 56,08 %**, toujours sous TWIN. La couverture du vote parité passe de 153 à 259 jours ; ce n’est donc pas un défaut d’activation. Les 59 jours supplémentaires sont séparés de Q4 et ne rendent pas le TRAIN continu. Ce test ne tranche pas entre décalage de distribution et faiblesse intrinsèque ; ne pas choisir la fenêtre sur 2020.

Rejouer `python run.py RACINE_ARTEFACTS DOSSIER_ZIP_Q4 DOSSIER_REST` avec NumPy ; le dépôt n’embarque pas les séries ni les prévisions par origine. Empreintes dans `results.json`. [Raccord REST/ZIP](../20261214_world_eth_rest_oct_month_bridge/REPORT.md), limité au prix/signe. Holdout 2022–26 intact.
