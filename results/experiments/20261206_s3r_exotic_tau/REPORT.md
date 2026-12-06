# Cycle 13 · TAU : un token sous trois horloges

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/7f22487d1eed92448477cbf6054c378805474621/research/s3r_exotic/PROTOCOL_13_TAU.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR. Temps physique, quartiles de variation plus plancher, ou quartiles de volume : tous les canaux sont connus à l'origine. Ancre = ORBIT-4 plus horloge UTC.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| ORBIT-4 | 54,28 % | 0,247525 |
| Ancre (11 champs) | 54,67 % | **0,247418** |
| Ancre + temps physique | 54,69 % | 0,247468 |
| Ancre + temps de variation, primaire | 54,68 % | 0,247442 |
| Ancre + temps de volume | 54,71 % | 0,247449 |
| Ancre + deux horloges adaptatives | 54,57 % | 0,247476 |

Primaire : +0,01 pp contre ancre (IC apparié mensuel [−0,12 ; +0,15]) et −0,01 pp contre temps physique (IC [−0,10 ; +0,07]). L’écart volume vs temps physique ne dépasse pas +0,02 pp (IC [−0,09 ; +0,12]). Les trois scores à 23 champs sont indiscernables ici ; le point secondaire à 54,71 % n’est pas un gain vérifié. Aucun candidat promu.

Tests : chemin uniforme, sommes des parts, signal de déplacement d’activité, futur et unités de volume. Rejeu métriques et cas bruts identique octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.tau --out exotic13` sous Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : substantiellement changer l'hypothèse, en estimant des états de marché appris et causaux plutôt qu'en multipliant les champs corrélés. L'ancre simple demeure le contrôle principal.
