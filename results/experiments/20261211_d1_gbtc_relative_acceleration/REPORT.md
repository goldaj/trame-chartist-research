# GBTC J+1 : l’accélération relative ne bat pas TWIN

[Protocole gelé](PROTOCOL.md), **480 jours TRAIN et 247 jours MONITOR 2021** à origines communes. TWIN et ses 1 826 étiquettes sont vérifiés sur les vraies clôtures BTC/USD à minuit. Inverser les cibles MONITOR ne modifie aucune prévision. Il s’agit du rendement excédentaire, pas de la prime absolue du fonds.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| TWIN | 57,92 % | 0,24876 | 0 / 0 |
| Accélération relative | 54,77 % | 0,24967 | 5 / 12 |
| Excès simple | 58,59 % | 0,24747 | 5 / 3 |
| Accélération BTC | 52,52 % | 0,25029 | 13 / 26 |
| Accélération retardée | 52,38 % | 0,25299 | 24 / 38 |

L'accélération dégrade le résultat (−3,15 points, intervalle apparié par semaine [−6,35 ; +0,06]). Le témoin d'excès simple fait **+0,67 point**, intervalle [−1,80 ; +3,18] et seulement deux corrections nettes. Pas de progrès établi, ne pas promouvoir ni réoptimiser sur 2021 ; le TWIN complet reste à 54,52 %. L'archive de la prime publiée à l'époque reste à rechercher.

Rejeu `PYTHONPATH=. python results/experiments/20261211_d1_gbtc_relative_acceleration/run.py cache-gbtc.json`, même [donnée GBTC](../20261211_d1_gbtc_quote_basis/REPORT.md) et archive des clôtures TRAME. Aucun prix, résultat par cas ou donnée 2022–26.
