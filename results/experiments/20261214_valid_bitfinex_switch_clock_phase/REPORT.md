# VALID — Une phase à 100 ms peut retarder la clôture de plusieurs secondes

285 fenêtres Bitfinex vérifiées. Cinq origines de regroupement UTC simulées (0, 20, 40, 60, 80 ms). Pour les deux seuils, exiger un certificat dans chaque phase ne supprime aucune clôture complète par rapport à la phase zéro, mais peut la retarder.

| Seuil d’alternances | Clôtures certaines toutes phases | Retard médian / max sur phase zéro | Retard ≥100 ms | Médian / max sur horloge 1 ms |
|---|---:|---:|---:|---:|
| 3 | 285 | 40 ms / 31,740 s | 4 | 89 ms / 92,955 s |
| 10 | 283 | 40 ms / 17,280 s | 7 | 90 ms / 67,935 s |

Le retard du certificat ne se borne pas à la largeur du groupe. Les phases peuvent manquer la preuve d’une bascule et devoir attendre d’autres transactions ; dans 13 fenêtres, une phase écarte en outre au moins une exécution dans un groupe non couvert au bord. Ces maxima portent sur les deux effets ensemble et ne mesurent **pas** la latence de l’exchange. Pour les prochains tests, indiquer si une frontière tardive manque certaines décisions à l’heure de prévision, plutôt que de rajouter systématiquement 100 ms. Aucun fit ni score.

Protocole `9df8d9684c247ff7386f77dccfac82bbdbc66852`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py CACHE_BITFINEX_GELÉ`.
