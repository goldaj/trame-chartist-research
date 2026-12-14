# J+1 : états ouverts des excursions BTC/ETH

346 jours WARM complets, 348/364 jours MONITOR couverts, repli TWIN ailleurs. Représentation cumulative de signes, pas d’excursions de prix ni d’horloge forcée entre actifs. Les conjonctions d’imbrication utilisent des écarts d’âge au moment de la décision, quand les deux excursions sont encore ouvertes, sans supposer la fermeture suivante.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) | Champs non constants en train |
|---|---:|---:|---:|---:|---:|
| TWIN | 55.838 % | 0 / 0 | 0.24999 | 0.00 | 0/0 |
| rolling | 55.461 % | 40 / 41 | 0.24764 | -3.84 | 7/8 |
| separate | 54.887 % | 57 / 60 | 0.24823 | -5.12 | 6/6 |
| joint | 55.304 % | 68 / 69 | 0.24983 | -5.29 | 8/8 |
| lag24 | 54.754 % | 68 / 71 | 0.24991 | -5.50 | 8/8 |
| last | 52.299 % | 65 / 77 | 0.25111 | -7.47 | 8/8 |

La variante « last » utilise la dernière heure connue au lieu de 24 états horaires agrégés. Au précontrôle de standardisation, un champ constant ne peut pas être divisé par son écart-type : les seuls champs constants sur WARM ont été retirés avant l’ajustement de leur bras. Aucun emploi de MONITOR pour ce choix. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
