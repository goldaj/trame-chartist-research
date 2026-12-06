# Cycle 19 · SPRING : mèches et rejet des bornes du range

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/64d1cbb84d7f6a014f06f054c1562658e902c47c/research/s3r_exotic/PROTOCOL_19_SPRING.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR. Les hauts/bas de la bougie close sont observés, mais on n’infère jamais leur ordre. Les échantillons restent tous inclus. Sur MONITOR, rejets hauts w=4/12/20 : 2414 / 1229 / 940 ; rejets bas : 2285 / 1136 / 754 ; doubles franchissements : 185 / 28 / 12.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre ORBIT + heure UTC | **54,72 %** | 0,247450 |
| + côtés symétriques | 54,67 % | **0,247208** |
| + côtés asymétriques (primaire) | 54,67 % | 0,247275 |
| + extrêmes sans mèches, même largeur | 54,64 % | 0,247508 |

Primaire : −0,05 pp vs ancre (IC apparié mensuel [−0,25 ; +0,14]) ; +0,03 pp vs sans mèches (IC [−0,12 ; +0,17]). Aucun intérêt directionnel net pour séparer les deux côtés : [−0,10 ; +0,09] pp contre symétrique. Le Brier un peu meilleur ne vaut pas une promotion sur la direction. Les H1 OHLC sont vérifiés contre le parseur original pour les dates, closes et volumes. Tests de retournement, doubles mèches, clôture en dehors de la borne et mutation du futur. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.spring --out exotic19` sous Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : tester une capacité en centaines de milliers de paramètres avec contrôles stricts, entrées enrichies de formes relatives multi-échelles et vérification de la capacité en conditions appariées. Ne pas traiter les petits écarts de Brier comme une validation.
