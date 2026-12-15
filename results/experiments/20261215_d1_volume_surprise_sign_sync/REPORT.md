# BTC J+1 : aligner une surprise de volume avec le signe du prix ne bat pas le résumé

Comparer chaque volume horaire à la même heure la veille, et pondérer signes/retours avec cette surprise, change **67 directions en 2020 et 34 en 2021** contre le résumé normalisé. Mais les changements se font dans le mauvais sens au total.

| BA BTC/USD lendemain | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Résumé normalisé | 59,752 % | 54,320 % |
| Volumes bien alignés avec le prix | 54,394 % | 53,826 % |
| Témoin rotation +6h | 54,716 % | 54,093 % |
| Témoin rotation −6h | 53,255 % | 54,334 % |

L’alignement réel ne bat pas les deux rotations et perd **5,36 points** contre le résumé en 2020 (IC mensuel apparié [−9,81 ; −0,44]). En 2021 aucun bras n'améliore TWIN. Les rotations sont des témoins, pas des événements censés être disponibles six heures plus tôt : toutes les bougies utilisées sont closes à l'origine. UTC contrôlée, résumé standardisé et TWIN reproduits, aucune donnée 2022–26 ni sortie individuelle. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
