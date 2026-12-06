# Cycle 11 · TIDE : régimes longs et horloge UTC

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/ce3fff5c664d71642c08e97906910ddd15eee37b/research/s3r_exotic/PROTOCOL_11_TIDE.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR. Aucune sélection de cas par régime. Le bloc horaire est horodaté à la clôture effectivement observable.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| ORBIT-4 | 54,28 % | 0,247525 |
| Horloge UTC seule | 50,75 % | 0,249791 |
| ORBIT + horloge | **54,67 %** | 0,247418 |
| ORBIT + régimes | 54,34 % | 0,247490 |
| Additif (23 champs) | 54,63 % | **0,247396** |
| Interactions (99 champs, primaire) | 54,55 % | 0,247490 |
| ORBIT répété, 99 colonnes | 54,22 % | 0,247842 |
| Interactions à horloge décalée | 54,43 % | 0,247637 |

Primaire : +0,27 pp vs ORBIT-4 (IC apparié [−0,03 ; +0,58]), +0,33 pp vs contrôle répété (IC [−0,01 ; +0,65]), et −0,08 pp vs montage additif (IC [−0,33 ; +0,16]). Pas de promotion. **54,67 %** est le meilleur score descriptif de ce cycle, obtenu par un bras secondaire. Aucun argument pour les interactions complexes ici. Nombres d’observations avec fenêtres 24/72/168 h complètes, avant masquage : TRAIN 60779 / 60779 / 60779 ; MONITOR 17520 / 17520 / 17520. L’horloge décalée au mois pair est un diagnostic imparfait (elle conserve une partie de la structure de semaine).

Vérification : masque de continuité, changement d’unité, horloge UTC, mutation du futur. Replay des métriques et cas bruts identique octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.tide --out exotic11` avec Python 3.12.16 / NumPy 2.3.5. [Empreintes et métriques](metrics.json), cas bruts hors Git ; jamais de cibles après 2021 dans ce cycle.

**Suite** : vérifier si le gain horaire descriptif est réparti dans le temps ou porté par un petit segment. Sans ouvrir de jeu réservé, utiliser des plis chronologiques préspécifiés et un modèle gelé par pli.
