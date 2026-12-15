# J+1 : synchroniser mèches et corps ne bat pas TWIN

En utilisant vingt-quatre heures closes et les mêmes jours BTC Bitstamp que TWIN, on mesure deux covariances centrées des mèches avec le corps horaire. Le test au marqueur de minuit et la troncature du flux à l'origine passent. La rotation de six heures conserve les mèches de chacune des demi-journées mais modifie au moins une covariance sur 366/366 puis 365/365 origines. TRAIN 1 075 et 1 441 jours, embargo 20 jours.

| BA | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Commun | 56,929 % | 53,758 % |
| Couplage réel | 54,862 % | 53,450 % |
| Couplage décalé | 55,099 % | 53,197 % |

Le couplage réel donne −1,790/−2,247 points face à TWIN (14/23 puis 11/19 réparations/dégradations) et ne bat pas la base commune dans aucun des deux plis. Face au témoin décalé, il perd 0,237 point puis gagne 0,254 ; les deux intervalles appariés par mois recouvrent zéro. Le choix de la bonne heure de synchronisation modifie la description, sans gain de direction validé. Pas de réserve.

Évaluer `research/trame_parallel/valid_midnight_marker.py` puis `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-volume-phase/check.py>`. Voir [protocole](PROTOCOL.md) et [métriques](metrics.json).