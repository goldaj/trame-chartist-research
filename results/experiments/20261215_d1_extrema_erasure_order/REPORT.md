# BTC J+1 : l’ordre des extrêmes peut basculer sans améliorer la direction

L’ordre du plus bas et du plus haut est certifiable à partir des bougies horaires pour **360/366 jours en 2020** et **363/365 en 2021**. Retirer une seule heure peut inverser cet ordre dans **42 puis 39** jours. Le token qui moyenne les 24 suppressions change néanmoins seulement **quatre décisions en 2020 et aucune en 2021** par rapport au même token sans suppression.

| BA BTC/USD lendemain | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Résumé normalisé | 59,752 % | 54,320 % |
| Ordre certifié sans suppression | 57,383 % | 53,237 % |
| Sensibilité à un effacement d’une heure | 57,942 % | 53,237 % |
| Témoin rotation de six heures | 58,199 % | 54,801 % |

Les rotations dépassent la grammaire naturelle sur les deux lots, sans dépasser TWIN en 2021. Cette année-là, le bras par suppression perd environ **1,08 point** contre le résumé (IC apparié [−1,955 ; −0,272]). Conclusion limitée au couple grammaire/décodeur : la sensibilité de l’ordre est réelle, mais ne rend pas les prévisions meilleures ici.

Si les extrêmes peuvent se produire dans la même barre, aucun ordre intrabougie n’est imposé. L’effacement artificiel ne répare pas de données réellement manquantes : le support des fenêtres admissibles est commun. Tests synthétiques et minuit UTC vérifiés, résumé normalisé reproduit, ni réserve ni résultats unitaires. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
