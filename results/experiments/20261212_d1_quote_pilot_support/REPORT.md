# D1 — Support brut : 62 désaccords pour apprendre, 56 pour vérifier

Simulation du calendrier avec latence **supposée**, fenêtres UTC et 75 % de minutes présentes de chaque côté de la coupure −3h. Pas d’issue ni de prix lu.

| Période d’origine | Dates TWIN | Couverture fraîche | Couverture décalée | Intersection | Désaccords plein/censuré en intersection |
|---|---:|---:|---:|---:|---:|
| 2018 TRAIN | 365 | 345 | 338 | **320 (87,67 %)** | **62** sur 69 |
| Jan.–oct. 2019 MONITOR | 304 | 302 | 302 | **300 (98,68 %)** | **56** sur 56 |

Minimums de 50 désaccords TRAIN et 180 journées MONITOR franchis dans ce **scénario d’horloge**. Les mois de janvier et mai 2018 ne conservent que 19/31 j chacun ; éviter la sélection rétrospective des périodes. L’échantillon utile au choix d’un modèle est beaucoup plus proche de 62/56 que de centaines de journées, et la BA sur 300 jours peut s’avérer très incertaine. Ne pas compter les **minutes** comme 938 483 cibles J+1. Aucun score n’est produit ; la réception, validité des prix et horodatage doivent encore être qualifiés.

Reproduire : `OPENBLAS_NUM_THREADS=1 python check.py`, [helper des plages](../20261212_world_best_bids_metadata_decoder/check.py) renommé `source_input.py`. [Protocole](PROTOCOL.md). Aucun accès réservé.
