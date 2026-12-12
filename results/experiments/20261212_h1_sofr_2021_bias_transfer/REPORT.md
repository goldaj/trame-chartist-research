# H+1 : le petit gain IQR SOFR de 2020 ne se répète pas en 2021
8 760 heures, 8 255 admissibles (238 éditions), 505 replis sur CUT. Même correcteur appris début 2019, aucun réglage en 2020 ou 2021.

| Variante | BA 2021 | Basculements non-hausse / hausse | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 53,807 % | — | — |
| IQR brut | 53,666 % | 43/0 | 15/28 |
| Décalage baissier constant | 53,796 % | 3/0 | 1/2 |
| IQR neutralisé | 53,764 % | 18/0 | 7/11 |
| IQR retardé cinq éditions | 53,707 % | 0/129 | 61/68 |
| Queue | 53,808 % | 6/0 | 3/3 |
| Taux médian | 50,312 % | 4 227/0 | 1 931/2 296 |
| Horloge/âge | 53,764 % | 29/11 | 18/22 |

L'IQR brut reproduit le **sens baissier des décisions** mais pas la justesse : −0,142 point par rapport à CUT (IC apparié mensuel 95 % [−0,336 ; +0,044]) après +0,171 point en 2020. Face au simple décalage baissier : −0,131 point [−0,294 ; +0,027]. Appariés en TRAIN sur un basculement seulement, le candidat et le décalage ne changent évidemment pas autant de dates en 2021 ; le faible échantillon de calibration interdit d'identifier une équivalence fine. Le verdict principal ne dépend pas de cet appariement : pas de gain sur CUT, aucun candidat retenu. La borne positive descriptive de 2020 ne suffit pas à valider un signal.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py SOFR_2019.json SOFR_2021.json`, même `cal19.py` que le [transfert 2020](../20261212_h1_sofr_2020_frozen_transfer/REPORT.md), [garde 2021](../20261212_world_sofr_calendar_2021_full/check.py) renommée `cal21.py`, mêmes métriques. Rien collecté sur la réserve 2022–26.
