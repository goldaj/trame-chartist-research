# Cycle 24 · RIFT : placement d’un retournement dans l’heure close

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/63070ec835572b349dacce9c066ec87c6b015d5b/research/s3r_exotic/PROTOCOL_24_RIFT.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR, couverture de raccord M1 complète. La cible reste le mouvement de l’heure suivante et tous les prix utilisés pour décrire le retournement viennent de l'heure déjà close.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre ORBIT + heure UTC | 54,72 % | 0,247450 |
| + au terme de l’heure (primaire) | 55,13 % | **0,246373** |
| + mêmes longueurs au début de l’heure | 54,76 % | 0,247261 |
| + mêmes blocs triés par activité | 55,20 % | 0,246553 |

Primaire : +0,41 pp vs ancre (IC apparié mensuel [−0,36 ; +1,13]), +0,37 vs début [−0,48 ; +1,14], −0,07 contre tri d’activité [−0,74 ; +0,57]. Le point de 55,20 % du témoin trié est descriptif : le contraste ne permet d’attribuer ni gain vérifié ni valeur distincte à l'ordre des blocs. Aucun candidat promu.

Tests sur cas de retournement, prix plats, inversion de signe et future minute. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.rift --out exotic24` (Python 3.12.16 / NumPy 2.3.5, archives Bitstamp épinglées). [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : séparer le pouvoir de classement de la calibration du décodeur. Comparer Ridge et régression logistique équilibrée sur la même petite ancre et sur RIFT, sans sélectionner un seuil sur MONITOR.
