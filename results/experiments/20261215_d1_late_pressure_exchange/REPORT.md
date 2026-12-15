# J+1 — Le volume tardif ne corrige pas TWIN

| Précision directionnelle équilibrée | 2018–19 (730 j) | 2020–21 (731 j) |
|---|---:|---:|
| TWIN | **51,32 %** | **56,32 %** |
| Correction globale sans signature | 50,70 % | 53,21 % |
| Différence de signes sans volume | 49,54 % | 51,75 % |
| Volumes inversés dans chaque plage | 52,41 % | 51,29 % |
| Volumes calés et contraste tardif–précoce | 48,57 % | 53,31 % |

Le contraste réel perd **2,76 et 3,01 points** contre TWIN (IC 95 % [−6,39 ; +0,55] et [−6,09 ; +0,13]). Il répare 75 puis 28 décisions et en dégrade 95 puis 50. Il ne bat pas le témoin inversé sur les deux périodes ; le Brier se dégrade par rapport à TWIN. Ces volumes agrégés ne disent pas quel côté a initié les transactions.

Précontrôle UTC indépendant réussi, y compris les deux dates de changement d’heure aux États-Unis. Vérification par troncature des entrées au repère de prévision, 730/731 jours entièrement couverts sur les deux lots respectifs. Le témoin sans signature est bien la correction par décision **TWIN**, comme indiqué dans le protocole malgré sa mention de la famille CUT par analogie. Réserve fermée. Rejeu depuis les données qualifiées : `PYTHONPATH=. python research/trame_parallel/valid_midnight_marker.py`, puis `flock -n ../d1-cycle.lock env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
