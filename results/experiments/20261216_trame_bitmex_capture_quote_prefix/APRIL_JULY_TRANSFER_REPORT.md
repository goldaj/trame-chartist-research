# BTC H+1 : le volume signé ne bat pas le témoin d'activité

[Protocole gelé](APRIL_JULY_TRANSFER_PROTOCOL.md) · [Code](signed-trade-april-july-transfer.py) · [Agrégats et empreintes](april-july-transfer-metrics.json)

Sur **96 nouvelles heures**, le volume signé obtient **54,77 %** de précision équilibrée : mieux que CUT local (**52,55 %**), mais moins que le témoin activité/fraîcheur (**54,97 %**). Six corrections et quatre erreurs ajoutées par rapport à CUT ; le témoin en fait sept et quatre. Le critère convenu **n'est pas rempli** : pas d'avantage sur le témoin, globalement ni en 2020. Le petit avantage de février ne se réplique pas face au témoin.

| Variante | 2020 (48 h) | 2021 (48 h) | Total (96 h) | Corrections / erreurs ajoutées vs CUT |
|---|---:|---:|---:|---:|
| CUT local | 47,91 % | 58,93 % | 52,55 % | 0 / 0 |
| Activité/fraîcheur | 52,43 % | 58,57 % | 54,97 % | 7 / 4 |
| + volume signé à 1 min | 49,74 % | 60,71 % | 54,77 % | 6 / 4 |
| + volume signé à 5 min | 47,57 % | 61,79 % | 54,64 % | 6 / 4 |
| + OFI carnet à 1 min | 52,43 % | 47,86 % | 50,39 % | 10 / 11 |
| + OFI et volume signé à 1 min | 45,57 % | 57,86 % | 52,16 % | 8 / 8 |

Les quatre jours sont disjoints de février et de novembre MONITOR ; le modèle n'a vu que les 24 heures TRAIN de novembre 2019. Toutes les 120 origines prévues sont présentes. 45 hausses et 51 baisses sur MONITOR, et 1 971 855 transactions sur les cinq dates, archivées en gzip intégral. Aucune valeur de la réserve 2022–2026. Horloge de capture et marge inchangées ; les fichiers gratuits de [Tardis](https://docs.tardis.dev/downloadable-csv-files/api) sont tous des débuts de mois. Le score ponctuel supérieur à 60 % en 2021 ne remplit pas l'objectif de confirmation.

**Décision :** ne pas optimiser de nouveau le seuil du volume signé sur ces mêmes journées. Chercher une source ou un découpage qui améliore les corrections par rapport au témoin, et réserver une cohorte de jours ordinaires pour juger la généralisation si elle devient accessible sans frais.

Rejeu avec les noms `YYYY-MM-DD-quotes.gz` et `YYYY-MM-DD-trades.gz`, manifeste date → SHA par type depuis les agrégats, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 signed-trade-april-july-transfer.py <racine CUT> <dossier Tardis> <manifest.json>`. Pas de données individuelles publiées.
