# Cycle 23 · COUPLE : prix et volume des minutes clôturées

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/6c09676ed646bbea4d3177e5d34105d7b10a1c57/research/s3r_exotic/PROTOCOL_23_COUPLE.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR ; raccord M1 complet pour tous les cas. Le volume total pondéré par le signe des retours ne donne pas les ordres agresseurs.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre ORBIT + heure UTC | 54,72 % | 0,247450 |
| + couplage 10 dernières minutes | 54,89 % | 0,247097 |
| + couplages 10/30/60, primaire | 54,87 % | 0,247077 |
| + volumes décalés de 7 minutes | 54,77 % | 0,247098 |
| + mêmes minutes, prix seul | 54,89 % | **0,246650** |

Primaire : +0,15 pp vs ancre (IC apparié mensuel [−0,23 ; +0,53]), +0,10 pp vs départage des volumes [−0,25 ; +0,45], −0,02 pp vs prix seul [−0,49 ; +0,47]. Rien ne démontre la valeur directionnelle ajoutée par le couplage du volume. Les trois extensions sont des diagnostics exploratoires, pas une promotion.

Tests du mi-rang avec égalités, corrélation, invariance d’unité de volume et mutation de l’heure cible. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.couple --out exotic23` (Python 3.12.16 / NumPy 2.3.5, archives Bitstamp épinglées). [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : tester directement si le placement du retournement entre la dernière tranche minute et le début de l'heure apporte un signal (prix seulement), face à l'information de même longueur située au début et sans changer la cible H1.
