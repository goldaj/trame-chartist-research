# VALID : la mémoire des trente dernières réponses n’aide pas le routeur J+1

Le routeur peut changer chaque jour mais ne consulte que les 30 résultats déjà connus dans son pli. La première origine utile a donc 30 jours de recul ; le témoin en a 60. Une assertion vérifie que chaque date de résultat est au plus tard l'origine de la prévision. Aucun résultat n'est transféré entre les deux années.

| BA | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Correcteur uniforme | 58,804 % | 54,053 % |
| Routeur 30 réponses récentes | 57,040 % | 54,574 % |
| Témoin 30 réponses plus anciennes | 58,008 % | 55,417 % |
| Oracle rétrospectif des quatre branches | 61,280 % | 59,255 % |

Le routeur récent effectue 7/5 puis 3/7 réparations/dégradations, le témoin 6/1 puis 2/3. Le routeur récent demeure sous le témoin dans les deux plis ; les intervalles appariés dépassent zéro dans les deux sens. Le meilleur plafond oracle de 2020 ne concerne que les réponses déjà connues. Comparé à TWIN+uniforme, les poids miroir ajoutent 2+4 corrections uniques en 2020, 0+2 en 2021, aucune autre partagée. Il n'y a pas de preuve de sélection fiable, ni de motif de continuer cette famille de poids avant une hypothèse non redondante. Réserve fermée. [Protocole](PROTOCOL.md), [métriques](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-poids/check.py> <pilote-D1-volume-phase/check.py>`.