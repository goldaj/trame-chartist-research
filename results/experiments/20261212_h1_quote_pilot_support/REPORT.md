# H1 — La densité d’horodatage suffit pour la taille du pilote, pas pour l’identifier comme causal

Fenêtre de 31 minutes consécutives, décalage d’une minute de publication **hypothétique**, bord strict, witness retardé sept jours. Aucune valeur de prix ou label lue.

| Lot | Origines CUT | Présent | Retardé 7 jours | Support commun |
|---|---:|---:|---:|---:|
| 2018 TRAIN | 8 760 | 7 691 | 7 523 | **6 933 (79,14 %)** |
| Jan.–oct. 2019 MONITOR | 7 296 | 7 155 | 7 155 | **7 017 (96,18 %)** |

Les minimums de 1 500 et 2 000 heures sont dépassés côté calendrier. Fortes disparités, notamment **81/744** (10,9 %) en janvier 2018 contre 742/744 en décembre 2018. Ne pas traiter les 97,42 % de couverture brute des ticks comme couverture uniforme des fenêtres ni le hors-support comme un échantillon aléatoire. Avant évaluation réelle, conserver le support commun pour les contrastes et publier aussi le résultat sur toute la cohorte avec repli CUT.

Aucune hypothèse de publication à une minute n’est prouvée par la densité du calendrier. Intégrité globale, unités et horloge restent à qualifier. [Protocole](PROTOCOL.md). Rejouer `OPENBLAS_NUM_THREADS=1 python check.py`, [helper des plages](../20261212_world_best_bids_metadata_decoder/check.py) renommé `source_input.py`. Aucun prix, aucun score ni donnée d’évaluation réservée.
