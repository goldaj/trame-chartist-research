# J+1 : la dispersion SOFR 2019 ne bat pas TWIN
184 jours H2 2019 (125 éditions reçues sous garde), TRAIN 147 jours/100 éditions à poids égaux. Métrique : précision équilibrée.

| Variante | H2 | H2 sans septembre | Corrections / dégradations H2 |
|---|---:|---:|---:|
| TWIN | 52,212 % | 54,544 % | — |
| Taux médian | 54,135 % | 54,442 % | 35/25 |
| Queue p99−médiane | 51,202 % | 55,405 % | 7/10 |
| IQR, primaire | 49,712 % | 53,274 % | 5/9 |
| IQR retardé | 51,538 % | 54,092 % | 5/7 |
| Horloge/âge | 48,654 % | 49,335 % | 12/17 |

Le primaire fait −2,500 points (IC descriptif six mois [−4,680 ; −0,466]). Le taux médian a +1,923 point brut sur le semestre [−4,666 ; +7,929] mais −0,102 point sans septembre : résultat non robuste. La queue gagne ponctuellement hors septembre, tout en étant derrière sur la fenêtre préfixée. Ne pas choisir un indicateur ni un mois d'après ces chiffres. Les entrées sont une [archive moderne qualifiée par garde](../20261212_world_sofr_calendar_2019/REPORT.md), pas des annonces intrajournalières. TWIN et cibles restent inchangés ; précontrôle UTC passé, aucun accès à la réserve.

Pour rejouer, `OPENBLAS_NUM_THREADS=1 python /chemin/check.py SOFR.json`, même helper TWIN/métriques que [le pilote de couverture](../20261212_d1_sofr_novelty_coverage/REPORT.md), et helper WORLD de calendrier 2019 sous `calendar_input.py`.
