# D1 : spécialiser les experts par amplitude ne résout pas la direction

Sur les **1 826 mêmes jours** de 2017–21, TWIN **54,521 %**. FIT 727 jours dont 453 grands mouvements (≥1 %) et CAL 364 dates distinctes. Les deux têtes de direction sont effectivement différentes : **1 034 désaccords (56,63 %)** en évaluation.

| Décodeur | BA | Réparations / dommages vs TWIN |
|---|---:|---:|
| Un modèle global | 49,788 % | 357 / 464 |
| Tête faibles amplitudes | 51,685 % | 365 / 441 |
| Tête fortes amplitudes | 47,962 % | 400 / 512 |
| Mélange à poids constant | 49,365 % | 359 / 470 |
| Mélange par risque causal brut | 48,974 % | 345 / 469 |
| Mélange par risque calibré en 2016 | 51,151 % | 362 / 452 |
| Prendre la tête de la vraie amplitude future | 49,570 % | 396 / 491 |

Même reconnaître parfaitement la **bonne catégorie d'amplitude** ne choisit pas la tête qui donnera le bon signe. Ce dernier témoin n’est pas l’oracle libre qui aurait le droit de prendre la tête correcte à chaque date. La calibration monotone, figée en 2016, dégrade par ailleurs le Brier du risque sur MONITOR de **0,21480 à 0,27306**. Le modèle le plus sophistiqué ne gagne ni contre le repère ni contre la tête faible seule. Aucun bras retenu.

Trois fixtures UTC, même [jeu d'archives Bitstamp épinglées](../20261214_d1_ordinal_target_direction/REPORT.md), et séparation des périodes du [pilote précédent](../20261214_d1_amplitude_gate_calibrated/REPORT.md). `python replay.py DOSSIER_ARCHIVES TWIN.npz` avec NumPy/scikit-learn, agrégats publiés. Pas de sélection sur les résultats ni ouverture de la réserve.
