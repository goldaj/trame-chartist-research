# SCALEECHO : deux scores identiques, 24 décisions différentes

Relecture figée des 1 826 mêmes cibles quotidiennes Bitstamp BTC/USD 2017–21, énergies et amplitudes du rapport [D1-207](../20261207_s3r_d1_scaleecho/REPORT.md). Dates, labels, seuils et probabilités de référence strictement identiques à TWIN. Aucun fit.

| Bras | Précision équilibrée | Réparées / ajoutées vs TWIN |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Énergie | 53,860 % | 4 / 16 |
| Amplitude | 53,860 % | 8 / 20 |
| Déphasage | 53,614 % | 13 / 29 |
| Moyenne énergie + amplitude | 53,970 % | 7 / 17 |
| Énergie + amplitude unanimes, sinon TWIN | 54,198 % | 3 / 9 |

L’énergie et l’amplitude réparent ensemble **trois** erreurs de TWIN, et chacune en répare respectivement **une** et **cinq** non réparées par l'autre. Elles ajoutent neuf erreurs communes et 18 erreurs non communes. Au total les deux bras divergent sur **24 dates**, malgré le score identique. Un arbitre qui connaîtrait le futur plafonnerait à **55,021 %** avec la paire et **55,521 %** en ajoutant le témoin déphasé (neuf réparations inédites). Les deux règles fixes réelles restent en dessous de TWIN. Cette famille gelée ne contient pas assez de réparations pour viser 60 % même avec une sélection parfaite sur cet échantillon ; cela ne borne pas les grammaires modifiées ou d’autres données.

[Protocole](./PROTOCOL.md), [script](./check.py), [agrégats annuels et empreintes](./metrics.json). Rejeu : `python check.py <archive-SCALEECHO> <archive-TWIN>`. Fixture à deux scores identiques et réparations disjointes vérifiée ; aucune ligne de prévision, aucun accès 2022–26.
