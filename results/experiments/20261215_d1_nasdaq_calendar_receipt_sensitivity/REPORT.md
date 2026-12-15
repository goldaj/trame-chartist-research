# J+1 : le calendrier Nasdaq réel ne change aucune direction

Le modèle est entraîné exactement comme dans le [pilote du calendrier nominal](../20261215_d1_weekday_age_isolation/REPORT.md). Seuls les âges des 15 origines de 2021 fixées dans [l’audit Nasdaq](../20261215_world_nasdaq_2021_session_calendar/REPORT.md) sont remplacés à l’inférence. Aucune nouvelle donnée de marché ni étiquette. L'assertion vérifie l'égalité **exacte** des 350 scores restants ; le marqueur de minuit passe. La vérification d'intégrité du JSON a refusé la copie avec un saut de ligne supplémentaire ; le blob exact d'origine a été restauré, sans modifier la règle.

| Branche | Score direction nominal/réel | Brier nominal → réel | Directions modifiées | Plafond sur les 15 dates seules |
|---|---:|---:|---:|---:|
| Âge | 54,334 % / 54,334 % | 0,249417 → 0,249322 | 0 | 55,698 % |
| Âge × rendements | 55,951 % / 55,951 % | 0,249702 → 0,249345 | 0 | 57,034 % |

Les 15 probabilités changent dans chaque branche, sans traverser le seuil. Et même si l'on corrigeait après coup **toutes** les erreurs sur ces seules dates, aucune des deux branches ne pourrait atteindre 60 %. C'est une borne de support, pas la preuve qu'un modèle correctement entraîné sur plusieurs millésimes de calendrier soit impossible. Le seuil et la réserve restent intacts. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-age/check.py> <calendrier/metrics.json> <pilote-phase-volume/check.py>`.