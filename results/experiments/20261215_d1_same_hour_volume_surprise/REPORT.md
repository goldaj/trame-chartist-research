# J+1 : l’activité anormale à la même heure ne bat pas la base

La comparaison d'une heure avec la veille est possible sur toutes les 366 puis 365 origines. Le décalage de 12 h modifie les coïncidences partout mais garde la moyenne de surprise de volume sur 24 h. La fixture pic et les contrôles de minuit/troncature causale passent.

| BA | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Base prix + volume | 59,470 % | 52,662 % |
| Surprise de même heure | 59,384 % | 52,943 % |
| Témoin décalé | 55,533 % | 51,058 % |

La surprise fait +3,851 points contre le témoin en 2020 ([+1,078 ; +6,618]), mais ne bat pas la base, qui obtient même 59,470 %. En 2021 les deux sont nettement sous TWIN. La surprise améliore le témoin sans prouver une valeur prédictive au-dessus de la base ni de la référence. Contrairement à la base, son intervalle d'écart à TWIN recouvre zéro même en 2020 (−0,563 à +5,982). Aucun seuil atteint, aucun accès réserve. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-volume-phase/check.py>`.