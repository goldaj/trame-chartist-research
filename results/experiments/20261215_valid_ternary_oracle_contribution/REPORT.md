# VALID : apport de la circulation à un sélecteur qui connaît les réponses

Toutes les branches sont refaites sans modification selon le [protocole](PROTOCOL.md). CUT, statistique commune et circulation absolue sont le menu témoin. Le sélecteur diagnostique sait, à chaque heure, si au moins une branche a eu raison. Il est donc irréalisable tel quel.

| Menu oracle (BA) | 2020 | 2021 |
|---|---:|---:|
| Témoin | 57,873 % | 55,101 % |
| Témoin + signé seul | 58,332 % | 55,227 % |
| Témoin + combiné | 58,344 % | 55,249 % |
| Les deux ajouts | 58,367 % | 55,272 % |

Sans le combiné, le signe couvre 40/11 erreurs supplémentaires ; avec lui, seulement 2/2 restent propres au signé. Le combiné en couvre 41/13, dont 38/9 en commun avec le signé. Ensemble l’ensemble du menu permet de réparer 3,57 % et 3,17 % des erreurs CUT, avant toute tentative de les reconnaître en temps réel. Ni le plafond local ni les recouvrements ne valident un bon sélecteur. Vu le peu de corrections uniques, ne pas multiplier les variantes de cette famille à budget identique. Ce menu local ne se compare pas directement au grand atlas H1.

Rejeu : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-ternaire/check.py> <pilote-H1-visibilité/check.py>` ; [résultats agrégés](metrics.json), aucune sortie par cas.