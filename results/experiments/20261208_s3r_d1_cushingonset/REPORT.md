# D1-586 CUSHINGONSET : la tension à Cushing apparaît le 15 avril dans le tableau suivi

Le classeur du [8 avril](../20261208_s3r_exotic_cushingvintage/REPORT.md) n'a pas encore de ligne distincte. L'édition suivante du 15 avril l'a, à 69,497 % contre 57,361 % au niveau national. Les semaines historiques renseignées dans l'édition du 15 avril ne sont pas des annonces indépendantes.

| Édition EIA | Cushing | National | Cushing / national | Première origine D1 UTC |
|---|---:|---:|---:|---|
| [15 avril](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_04_15/wpsr_2020_04_15.php) | 69,497 % | 57,361 % | 1,212× | 17 avril |
| [22 avril](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_04_22/wpsr_2020_04_22.php) | 75,773 % | 59,833 % | 1,266× | 24 avril |
| [29 avril](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_04_29/wpsr_2020_04_29.php) | 80,553 % | 60,900 % | 1,323× | 1er mai |
| [28 mai](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_05_28/wpsr_2020_05_28.php) | 67,521 % | 62,245 % | 1,085× | 30 mai |
| [3 juin](https://www.eia.gov/petroleum/supply/weekly/archive/2020/2020_06_03/wpsr_2020_06_03.php) | 65,289 % | 60,689 % | 1,076× | 5 juin |

Dans le classeur du 3 juin, la semaine déjà publiée du **22 mai** est révisée : Cushing monte de 0,061 point, le national baisse de 1,666 point, le ratio relatif passe de 1,085× à 1,116×. Comparer les publications consécutives du 28 mai et du 3 juin mélange donc signal physique et changement de base. Conserver les deux éditions, identifier explicitement cette rupture et écarter la transition pour un témoin à définition constante. Ne jamais substituer la valeur du 3 juin à celle disponible le 28 mai.

L'[index EIA](https://www.eia.gov/petroleum/supply/weekly/archive/) donne au maximum 38 éditions à compter du 15 avril 2020 et 52 en 2021. Une seule prévision D1 par annonce ne peut donc pas atteindre 90 épisodes TRAIN **et** laisser un test séparé dans cette période ; au moins la dernière sortie, à origine UTC du 31/12/2021, aurait une cible hors période. Répéter le même état durant une semaine n'ajoute pas d'annonces indépendantes. Les cinq paires supplémentaires qualifient les éditions, pas une couverture complète ni l'heure publique de l'annexe.

[Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/cushingonset_d1.py). Rejeu identique deux fois avec `python research/token_grammar/cushingonset_d1.py DOSSIER_DES_CINQ_XLSX`, vérification cellule, ratios, SHA-256 et dates UTC été/hiver. Aucun ajustement, score ou accès à la réserve.
