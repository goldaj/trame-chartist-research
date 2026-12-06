# Cycle 25 · CALIBRE : la perte change-t-elle le résultat de RIFT ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/564d9b21e7b24b41549ccf06a76b7841694c25ee/research/s3r_exotic/PROTOCOL_25_CALIBRE.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR. Même seuil appris sur TRAIN, probabilités du modèle équilibré corrigées au prior TRAIN pour la comparaison Brier.

| Encodage | Ridge | Logistique | Logistique équilibrée | Brier équilibrée |
|---|---:|---:|---:|---:|
| Ancre ORBIT + heure UTC | 54,72 % | 54,71 % | 54,70 % | 0,247448 |
| RIFT terminal | 55,13 % | 55,15 % | 55,15 % (primaire) | **0,246373** |
| RIFT, blocs triés par activité | 55,20 % | 55,23 % | 55,24 % | 0,246548 |

Primaire : +0,015 pp vs Ridge à entrées égales (IC apparié mensuel [−0,033 ; +0,057]), +0,45 pp vs ancre équilibrée [−0,31 ; +1,16] et −0,09 vs tri équilibré [−0,79 ; +0,57]. Le changement de perte n’apporte pas de gain significatif. Le 55,24 % reste un point secondaire sur le MONITOR usé, sans promotion et sans validation indépendante.

Vérifications : retour exact du prior sur entrées constantes, parité bit à bit des trois prédictions Ridge du cycle 24, et double exécution à l’identique. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.calibre --out exotic25` sous Python 3.12.16 / NumPy 2.3.5 avec les archives épinglées. [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : passer à un audit de stabilité de RIFT sur périodes chronologiques plus anciennes, sans ouvrir de nouvelles cibles réservées et sans réutiliser le classement comme confirmation.
