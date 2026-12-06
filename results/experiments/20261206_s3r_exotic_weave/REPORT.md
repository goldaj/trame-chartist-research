# Cycle 09 · WEAVE : décodeur non linéaire à budgets appariés

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/598971688effb8d1629845047b78404e51f4828f/research/s3r_exotic/PROTOCOL_09_WEAVE.md). Même H1 BTC/USD, 60 779 entraînement, 17 520 MONITOR. 24 entraînements CPU (3 graines × 4 bras × 2 tailles), 121 entrées. Tous les bras d'une taille et graine partent des mêmes poids et voient les mêmes mini-lots. Scores sur la moyenne des probabilités des trois graines.

| Encodage | 985 paramètres | 15 745 paramètres | Brier à 15 745 |
|---|---:|---:|---:|
| Retours bruts | 52,79 % | 52,73 % | 0,249252 |
| ORBIT-4 répliqué | 54,25 % | 54,09 % | 0,248058 |
| ORBIT + BRAID | 53,93 % | 53,81 % | 0,248063 |
| ORBIT + cordes | 53,96 % | 53,61 % | 0,247871 |

Ridge ORBIT-4 : 54,28 %, Brier 0,247525. Primaire ORBIT + BRAID à 15 745 paramètres : −0,47 pp vs le Ridge (IC 95 % mensuel apparié [−1,01 ; +0,06]), −0,28 pp vs ORBIT répliqué (IC [−0,80 ; +0,20]), +0,20 pp vs cordes (IC [−0,26 ; +0,64]). Aucun candidat promu. Monter en taille n'apporte pas de gain dans ces conditions. Le nombre de paramètres nominal est apparié ; les entrées répétées et nulles réduisent la dimension informative effective.

`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.weave --out exotic09` sur Python 3.12.16, NumPy 2.3.5, torch CPU 2.10.0. Contrats de normalisation, largeur, lots et poids initiaux vérifiés, puis exécution intégrale rejouée : métriques, sorties par cas et checkpoints identiques octet pour octet. [Métriques et empreintes](metrics.json), données par cas et poids hors Git. Aucun jeu réservé ouvert.

**Suite** : changer la source d'information plutôt que grossir le décodeur. Comparer un token H1 décrit par la géométrie des minutes *déjà closes*, avec et sans ordre des événements internes. Décider le traitement des minutes absentes avant calcul ; ne pas assimiler un éventuel filtrage de couverture à un gain de prédiction.
